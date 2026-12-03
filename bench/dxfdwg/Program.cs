// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 The Tecnigrafo authors
//
// DXF to DWG with ACadSharp, with the one cause found by AutoCAD taken away
// (docs/analisi.md § 4.4): the plot style dictionary points to an
// ACDBPLACEHOLDER that is not in the written DWG. If AutoCAD opens these
// files, that cause was enough; if not, its recovery says what else is
// missing.
//
//     DxfDwg placeholder <in.dxf> <original.dwg> <out.dwg> <report.json>
//         Read the DXF, give the ACAD_PLOTSTYLENAME dictionary the
//         placeholders and the default entry of the original DWG (same
//         names and handles), and write the DWG. The report lists the types
//         of the objects of the original DWG that are missing in the
//         document read from the DXF, before and after the fix.
//
//     DxfDwg styles <in.dxf> <original.dwg> <out.dwg> <report.json>
//         As placeholder, and in addition replace the entries of the
//         ACAD_TABLESTYLE and ACAD_VISUALSTYLE dictionaries with copies of
//         the objects read from the original DWG, with the same names and
//         handles: the other two objects that AutoCAD's recovery repaired
//         or discarded in the placeholder files (docs/analisi.md § 8).
//
//     DxfDwg omit <TYPES> <in.dxf> <original.dwg> <out.dwg> <report.json>
//         As styles, and in addition omit the entities whose DXF type is in
//         the comma-separated TYPES, in every block, together with their
//         entries in groups and in the draw order tables, as Tecnigrafo
//         would omit a raw type without an encoder (draft ADR, points 9 and
//         10). If the drawing has none of them, nothing is written and the
//         report says "skipped".

using System;
using System.Collections;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Text.Json;
using ACadSharp;
using ACadSharp.IO;
using ACadSharp.Objects;

internal static class Program
{
    private static readonly List<string> Notes = new List<string>();

    private static int Main(string[] args)
    {
        CultureInfo.DefaultThreadCurrentCulture = CultureInfo.InvariantCulture;
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        Encoding.RegisterProvider(CodePagesEncodingProvider.Instance);

        var report = new Dictionary<string, object>();
        string reportPath = args.Length > 0 ? args[args.Length - 1] : null;
        int status = 0;
        try
        {
            if (args.Length == 6 && args[0] == "omit")
            {
                var types = new HashSet<string>(args[1].Split(','), StringComparer.Ordinal);
                CadDocument doc = ReadDxf(args[2]);
                CadDocument original = ReadDwg(args[3]);
                report["missing_before"] = MissingByType(original, doc);
                Dictionary<string, object> omitted = Omit(doc, types);
                report["omitted"] = omitted;
                if ((int)omitted["entities"] == 0)
                {
                    report["skipped"] = true;
                }
                else
                {
                    report["fix"] = FixPlotStyles(original, doc);
                    report["styles"] = new Dictionary<string, object>
                    {
                        [CadDictionary.AcadTableStyle] = ReplaceEntries(original, doc, CadDictionary.AcadTableStyle),
                        [CadDictionary.AcadVisualStyle] = ReplaceEntries(original, doc, CadDictionary.AcadVisualStyle),
                    };
                    report["missing_after"] = MissingByType(original, doc);
                    DwgWriter.Write(args[4], doc, new DwgWriterConfiguration(), Collect);
                }
            }
            else if (args.Length == 5 && (args[0] == "placeholder" || args[0] == "styles"))
            {
                CadDocument doc = ReadDxf(args[1]);
                CadDocument original = ReadDwg(args[2]);
                report["missing_before"] = MissingByType(original, doc);
                report["fix"] = FixPlotStyles(original, doc);
                if (args[0] == "styles")
                {
                    report["styles"] = new Dictionary<string, object>
                    {
                        [CadDictionary.AcadTableStyle] = ReplaceEntries(original, doc, CadDictionary.AcadTableStyle),
                        [CadDictionary.AcadVisualStyle] = ReplaceEntries(original, doc, CadDictionary.AcadVisualStyle),
                    };
                }

                report["missing_after"] = MissingByType(original, doc);
                DwgWriter.Write(args[3], doc, new DwgWriterConfiguration(), Collect);
            }
            else
            {
                Console.Error.WriteLine("usage: see the comment at the top of Program.cs");
                return 2;
            }
        }
        catch (Exception ex)
        {
            report["exception"] = ex.GetType().Name + ": " + ex.Message;
            status = 1;
        }

        report["notifications"] = Notes;
        if (reportPath != null)
        {
            File.WriteAllText(reportPath, JsonSerializer.Serialize(report));
        }

        return status;
    }

    private static void Collect(object sender, NotificationEventArgs e)
    {
        Notes.Add(e.NotificationType + ": " + e.Message);
    }

    private static CadDocument ReadDwg(string path)
    {
        var configuration = new DwgReaderConfiguration
        {
            Failsafe = true,
            KeepUnknownEntities = true,
            KeepUnknownNonGraphicalObjects = true,
        };
        return DwgReader.Read(path, configuration, Collect);
    }

    private static CadDocument ReadDxf(string path)
    {
        var configuration = new DxfReaderConfiguration
        {
            Failsafe = true,
            KeepUnknownEntities = true,
            KeepUnknownNonGraphicalObjects = true,
        };
        return DxfReader.Read(path, configuration, Collect);
    }

    // CadDocument keeps every object by handle in a private field; the bench
    // reads it the same way (bench/acadsharp/Program.cs).
    private static Dictionary<ulong, object> Objects(CadDocument doc)
    {
        var field = typeof(CadDocument).GetField("_cadObjects", BindingFlags.Instance | BindingFlags.NonPublic);
        var result = new Dictionary<ulong, object>();
        foreach (DictionaryEntry e in (IDictionary)field.GetValue(doc))
        {
            result[(ulong)e.Key] = e.Value;
        }

        return result;
    }

    private static string TypeName(object o)
    {
        return o is CadObject c && c.ObjectName != null ? c.ObjectName : o.GetType().Name;
    }

    private static Dictionary<string, int> MissingByType(CadDocument original, CadDocument doc)
    {
        var present = Objects(doc);
        var missing = new SortedDictionary<string, int>(StringComparer.Ordinal);
        foreach (var pair in Objects(original))
        {
            if (!present.ContainsKey(pair.Key))
            {
                string name = TypeName(pair.Value);
                missing[name] = missing.TryGetValue(name, out int n) ? n + 1 : 1;
            }
        }

        return new Dictionary<string, int>(missing);
    }

    private static string Hex(ulong handle)
    {
        return handle.ToString("X", CultureInfo.InvariantCulture);
    }

    // CadObject.Handle has an internal setter.
    private static void SetHandle(CadObject o, ulong handle)
    {
        typeof(CadObject).GetProperty("Handle").GetSetMethod(true).Invoke(o, new object[] { handle });
    }

    private static Dictionary<string, object> FixPlotStyles(CadDocument original, CadDocument doc)
    {
        var fix = new Dictionary<string, object>();
        var added = new List<string>();
        var notes = new List<string>();
        fix["added"] = added;
        fix["notes"] = notes;

        if (!original.RootDictionary.TryGetEntry(CadDictionary.AcadPlotStyleName, out CadDictionary source))
        {
            notes.Add("no ACAD_PLOTSTYLENAME in the original DWG");
            return fix;
        }

        if (!doc.RootDictionary.TryGetEntry(CadDictionary.AcadPlotStyleName, out CadDictionary target))
        {
            notes.Add("no ACAD_PLOTSTYLENAME in the document read from the DXF");
            return fix;
        }

        fix["dxf_dictionary_type"] = target.GetType().Name;
        fix["dxf_entries_before"] = target.EntryNames.Zip(target.EntryHandles, (n, h) => n + "=" + Hex(h)).ToList();
        if (target is CadDictionaryWithDefault before)
        {
            fix["dxf_default_before"] = before.DefaultEntry == null ? null : Hex(before.DefaultEntry.Handle);
        }

        var present = Objects(doc);
        foreach (string name in source.EntryNames)
        {
            if (!source.TryGetEntry(name, out NonGraphicalObject entry) || !(entry is AcdbPlaceHolder))
            {
                continue;
            }

            if (target.ContainsKey(name))
            {
                continue;
            }

            AcdbPlaceHolder placeholder;
            if (present.TryGetValue(entry.Handle, out object existing))
            {
                placeholder = existing as AcdbPlaceHolder;
                if (placeholder == null)
                {
                    notes.Add("handle " + Hex(entry.Handle) + " is a " + TypeName(existing) + " in the DXF document");
                    continue;
                }
            }
            else
            {
                placeholder = new AcdbPlaceHolder();
                SetHandle(placeholder, entry.Handle);
            }

            target.Add(name, placeholder);
            added.Add(name + "=" + Hex(placeholder.Handle));
        }

        if (source is CadDictionaryWithDefault withDefault && withDefault.DefaultEntry != null)
        {
            ulong handle = withDefault.DefaultEntry.Handle;
            if (target is CadDictionaryWithDefault after)
            {
                if (after.DefaultEntry == null || after.DefaultEntry.Handle != handle)
                {
                    if (Objects(doc).TryGetValue(handle, out object entry) && entry is CadObject cadObject)
                    {
                        after.DefaultEntry = cadObject;
                        added.Add("default=" + Hex(handle));
                    }
                    else
                    {
                        notes.Add("default entry " + Hex(handle) + " not found after the fix");
                    }
                }
            }
            else
            {
                notes.Add("the dictionary read from the DXF has no default entry");
            }
        }

        fix["dxf_entries_after"] = target.EntryNames.Zip(target.EntryHandles, (n, h) => n + "=" + Hex(h)).ToList();
        return fix;
    }

    private static Dictionary<string, object> Omit(CadDocument doc, HashSet<string> types)
    {
        var byType = new SortedDictionary<string, int>(StringComparer.Ordinal);
        int fromGroups = 0;
        int fromSortents = 0;
        foreach (var block in doc.BlockRecords.ToList())
        {
            foreach (var entity in block.Entities.Where(e => types.Contains(e.ObjectName)).ToList())
            {
                foreach (var group in doc.Groups.ToList())
                {
                    if (group.Remove(entity))
                    {
                        fromGroups++;
                    }
                }

                if (block.SortEntitiesTable != null && block.SortEntitiesTable.Remove(entity))
                {
                    fromSortents++;
                }

                block.Entities.Remove(entity);
                byType[entity.ObjectName] = byType.TryGetValue(entity.ObjectName, out int n) ? n + 1 : 1;
            }
        }

        return new Dictionary<string, object>
        {
            ["entities"] = byType.Values.Sum(),
            ["by_type"] = new Dictionary<string, int>(byType),
            ["from_groups"] = fromGroups,
            ["from_sortents"] = fromSortents,
        };
    }

    // Replace every entry of a root dictionary with a copy of the object of
    // the original DWG, keeping its name and handle. The copy keeps its
    // references to the objects of the original document: the writer only
    // needs their handles, which are the same in the two documents.
    private static Dictionary<string, object> ReplaceEntries(CadDocument original, CadDocument doc, string dictionaryName)
    {
        var result = new Dictionary<string, object>();
        var replaced = new List<string>();
        var notes = new List<string>();
        result["replaced"] = replaced;
        result["notes"] = notes;

        if (!original.RootDictionary.TryGetEntry(dictionaryName, out CadDictionary source)
            || !doc.RootDictionary.TryGetEntry(dictionaryName, out CadDictionary target))
        {
            notes.Add("dictionary missing in one of the two documents");
            return result;
        }

        foreach (string name in source.EntryNames)
        {
            if (!source.TryGetEntry(name, out NonGraphicalObject entry))
            {
                continue;
            }

            target.Remove(name);
            if (Objects(doc).TryGetValue(entry.Handle, out object other))
            {
                notes.Add(name + ": handle " + Hex(entry.Handle) + " still used by a " + TypeName(other));
                continue;
            }

            var copy = (NonGraphicalObject)entry.Clone();
            SetHandle(copy, entry.Handle);
            target.Add(name, copy);
            if (copy.Handle != entry.Handle)
            {
                notes.Add(name + ": written with handle " + Hex(copy.Handle) + " instead of " + Hex(entry.Handle));
            }

            replaced.Add(name + "=" + Hex(copy.Handle));
        }

        return result;
    }
}
