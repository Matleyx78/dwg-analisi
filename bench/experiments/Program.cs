// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 The Tecnigrafo authors
//
// Variants of DWG files written by ACadSharp that change one thing at a
// time, to find out with AutoCAD why some written files do not open
// (step 5 of tecnigrafo#1082, docs/analisi.md § 4.3).
//
//     Experiments classes-zero <in.dwg> <out.dwg> <report.json>
//         Read a DWG and write it back with the version of every class set
//         to 0, as ACadSharp does when the drawing comes from a DXF.
//
//     Experiments classes-from <in.dxf> <original.dwg> <out.dwg> <report.json>
//         Read a DXF and write it as DWG with the versions of the classes
//         taken from the original DWG.
//
//     Experiments blocks <variant> <in.dwg> <out.dwg> <report.json>
//         Read a DWG, take one thing away and write it back. Variants:
//         none, no-minsert, no-multiline-attributes, no-attributes,
//         no-nested-inserts.

using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Text.Json;
using ACadSharp;
using ACadSharp.Classes;
using ACadSharp.Entities;
using ACadSharp.IO;
using ACadSharp.Tables;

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
            if (args.Length == 4 && args[0] == "classes-zero")
            {
                CadDocument doc = ReadDwg(args[1]);
                int n = 0;
                foreach (DxfClass c in doc.Classes)
                {
                    c.DwgVersion = (ACadVersion)0;
                    SetMaintenance(c, 0);
                    n++;
                }

                report["classes_changed"] = n;
                Write(doc, args[2]);
            }
            else if (args.Length == 5 && args[0] == "classes-from")
            {
                CadDocument doc = ReadDxf(args[1]);
                CadDocument original = ReadDwg(args[2]);
                var copied = new List<string>();
                var missing = new List<string>();
                foreach (DxfClass c in doc.Classes)
                {
                    if (original.Classes.TryGetByName(c.DxfName, out DxfClass o))
                    {
                        c.DwgVersion = o.DwgVersion;
                        SetMaintenance(c, GetMaintenance(o));
                        copied.Add(c.DxfName);
                    }
                    else
                    {
                        missing.Add(c.DxfName);
                    }
                }

                report["classes_copied"] = copied;
                report["classes_not_in_original"] = missing;
                Write(doc, args[3]);
            }
            else if (args.Length == 5 && args[0] == "blocks")
            {
                CadDocument doc = ReadDwg(args[2]);
                report["removed"] = RemoveBlockParts(doc, args[1]);
                Write(doc, args[3]);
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

    private static void Write(CadDocument doc, string path)
    {
        DwgWriter.Write(path, doc, new DwgWriterConfiguration(), Collect);
    }

    // DxfClass.MaintenanceVersion is internal in ACadSharp.
    private static PropertyInfo MaintenanceProperty()
    {
        return typeof(DxfClass).GetProperty(
            "MaintenanceVersion", BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic);
    }

    private static short GetMaintenance(DxfClass c)
    {
        return (short)MaintenanceProperty().GetValue(c);
    }

    private static void SetMaintenance(DxfClass c, short value)
    {
        MaintenanceProperty().SetValue(c, value);
    }

    private static bool IsLayoutBlock(BlockRecord record)
    {
        return record.Name.StartsWith("*Model_Space", StringComparison.OrdinalIgnoreCase)
            || record.Name.StartsWith("*Paper_Space", StringComparison.OrdinalIgnoreCase);
    }

    private static Dictionary<string, int> RemoveBlockParts(CadDocument doc, string variant)
    {
        var removed = new Dictionary<string, int>();
        void Count(string key)
        {
            removed[key] = removed.TryGetValue(key, out int n) ? n + 1 : 1;
        }

        foreach (BlockRecord record in doc.BlockRecords.ToList())
        {
            foreach (Entity entity in record.Entities.ToList())
            {
                switch (variant)
                {
                    case "none":
                        break;
                    case "no-minsert":
                        if (entity is Insert minsert && minsert.IsMultiple)
                        {
                            record.Entities.Remove(minsert);
                            Count("MINSERT");
                        }

                        break;
                    case "no-multiline-attributes":
                        if (entity is Insert withMultiline)
                        {
                            foreach (AttributeEntity att in withMultiline.Attributes.ToList())
                            {
                                if (att.AttributeType != AttributeType.SingleLine)
                                {
                                    withMultiline.Attributes.Remove(att);
                                    Count("ATTRIB");
                                }
                            }
                        }
                        else if (entity is AttributeDefinition def && def.AttributeType != AttributeType.SingleLine)
                        {
                            record.Entities.Remove(def);
                            Count("ATTDEF");
                        }

                        break;
                    case "no-attributes":
                        if (entity is Insert withAttributes)
                        {
                            foreach (AttributeEntity att in withAttributes.Attributes.ToList())
                            {
                                withAttributes.Attributes.Remove(att);
                                Count("ATTRIB");
                            }
                        }

                        break;
                    case "no-nested-inserts":
                        if (entity is Insert nested && !IsLayoutBlock(record))
                        {
                            record.Entities.Remove(nested);
                            Count("INSERT");
                        }

                        break;
                    default:
                        throw new ArgumentException("unknown variant " + variant);
                }
            }
        }

        return removed;
    }
}
