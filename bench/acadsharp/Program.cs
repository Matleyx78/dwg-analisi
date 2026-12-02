// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 The Tecnigrafo authors
//
// Driver of the bench around ACadSharp.
//
//     DwgBench read <in.dwg> <out.dxf> <report.json>
//         Read a DWG with DwgReader (unknown objects kept), write it back as
//         DXF with DxfWriter (all header variables) and report the objects
//         of the document, the notifications and the exceptions.
//
// The report lists every object of the document with its handle, its C#
// class, its DXF name and whether ACadSharp kept it as an unknown object.

using System;
using System.Collections;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Reflection;
using System.Text;
using System.Text.Json;
using ACadSharp;
using ACadSharp.Entities;
using ACadSharp.IO;
using ACadSharp.Objects;

internal static class Program
{
    private sealed class Note
    {
        public string Stage;
        public string Type;
        public string Message;
    }

    private static int Main(string[] args)
    {
        CultureInfo.DefaultThreadCurrentCulture = CultureInfo.InvariantCulture;
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        Encoding.RegisterProvider(CodePagesEncodingProvider.Instance);

        if (args.Length == 4 && args[0] == "read")
        {
            return Read(args[1], args[2], args[3]);
        }

        Console.Error.WriteLine("usage: DwgBench read <in.dwg> <out.dxf> <report.json>");
        return 2;
    }

    private static NotificationEventHandler Collect(List<Note> notes, string stage)
    {
        return (sender, e) => notes.Add(new Note
        {
            Stage = stage,
            Type = e.NotificationType.ToString(),
            Message = e.Message,
        });
    }

    private static int Read(string input, string outDxf, string reportPath)
    {
        var notes = new List<Note>();
        var report = new Dictionary<string, object>();
        int status = 0;
        CadDocument doc = null;

        var watch = Stopwatch.StartNew();
        try
        {
            var configuration = new DwgReaderConfiguration
            {
                Failsafe = true,
                KeepUnknownEntities = true,
                KeepUnknownNonGraphicalObjects = true,
            };
            doc = DwgReader.Read(input, configuration, Collect(notes, "read"));
        }
        catch (Exception ex)
        {
            report["read_exception"] = ex.GetType().Name + ": " + ex.Message;
            status = 1;
        }
        report["read_ms"] = watch.ElapsedMilliseconds;

        if (doc != null)
        {
            report["version"] = doc.Header.Version.ToString();
            report["objects"] = DescribeObjects(doc, report);

            watch.Restart();
            try
            {
                var configuration = new DxfWriterConfiguration
                {
                    WriteAllHeaderVariables = true,
                };
                DxfWriter.Write(outDxf, doc, false, configuration, Collect(notes, "dxf"));
            }
            catch (Exception ex)
            {
                report["dxf_exception"] = ex.GetType().Name + ": " + ex.Message;
                status = 1;
            }
            report["dxf_ms"] = watch.ElapsedMilliseconds;
        }

        report["notifications"] = notes;
        WriteReport(reportPath, report);
        return status;
    }

    // Every object of the document. CadDocument keeps them in a private
    // dictionary indexed by handle; reflection is enough for a bench.
    private static List<Dictionary<string, object>> DescribeObjects(
        CadDocument doc, Dictionary<string, object> report)
    {
        var list = new List<Dictionary<string, object>>();
        FieldInfo field = typeof(CadDocument).GetField(
            "_cadObjects", BindingFlags.NonPublic | BindingFlags.Instance);
        if (field == null || field.GetValue(doc) is not IDictionary objects)
        {
            report["objects_note"] = "CadDocument._cadObjects not found";
            return list;
        }

        foreach (DictionaryEntry entry in objects)
        {
            if (entry.Value is not CadObject obj)
            {
                continue;
            }

            string name;
            try
            {
                name = obj.ObjectName;
            }
            catch (Exception)
            {
                name = null;
            }

            list.Add(new Dictionary<string, object>
            {
                ["handle"] = obj.Handle.ToString("X", CultureInfo.InvariantCulture),
                ["class"] = obj.GetType().Name,
                ["name"] = name,
                ["unknown"] = obj is UnknownEntity || obj is UnknownNonGraphicalObject,
            });
        }

        return list;
    }

    private static void WriteReport(string path, Dictionary<string, object> report)
    {
        var options = new JsonSerializerOptions
        {
            IncludeFields = true,
            WriteIndented = false,
        };
        File.WriteAllText(path, JsonSerializer.Serialize(report, options));
    }
}
