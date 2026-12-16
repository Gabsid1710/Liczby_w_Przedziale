using System.Diagnostics;
using System.Text;

record struct Rec(long Id, long Value);
class Dataset { public string Name = ""; public List<Rec> Recs = new(); }

static class Program
{
    internal static bool FilterRange(Rec[] data, long lo, long hi, List<long> output)
    {
        if (lo > hi) return false;
        for (int i = 0; i < data.Length; i++)
            if (data[i].Value >= lo && data[i].Value <= hi)
                output.Add(data[i].Id);
        return true;
    }

    internal static List<Dataset> Load(string path)
    {
        var sets = new List<Dataset>();
        foreach (var raw in File.ReadLines(path))
        {
            var line = raw.Trim();
            if (line.Length == 0) continue;
            if (line[0] == '#')
            {
                int pos = line.IndexOf("Dataset:", StringComparison.Ordinal);
                if (pos >= 0) sets.Add(new Dataset { Name = line[(pos + 8)..].Trim() });
                continue;
            }
            int c = line.IndexOf(',');
            if (c < 0 || sets.Count == 0) continue;
            sets[^1].Recs.Add(new Rec(long.Parse(line.AsSpan(0, c)), long.Parse(line.AsSpan(c + 1))));
        }
        return sets;
    }

    internal static bool IntervalFor(string name, out long lo, out long hi)
    {
        string t = name[(name.LastIndexOf('_') + 1)..];
        (lo, hi) = (0, 0);
        switch (t)
        {
            case "Boundary": (lo, hi) = (1, 100); return true;
            case "Negative": (lo, hi) = (-100, -1); return true;
            case "Single": (lo, hi) = (5, 5); return true;
        }
        return false;
    }

    internal static void Main(string[] args)
    {
        string dir = args.Length > 0 ? args[0] : Path.Combine("..", "..", "..", "..", "..", "Data");
        int reps = args.Length > 1 ? int.Parse(args[1]) : 200;
        string csvPath = args.Length > 2 ? args[2] : Path.Combine("..", "..", "..", "..", "..", "Results", "times_cs.csv");
        const int warmup = 50;

        var sb = new StringBuilder("lang,size,dataset,rep,time_ns,result_count,correct\n");
        double nsPerTick = 1e9 / Stopwatch.Frequency;
        long sink = 0; int rejected = 0;
        
        var files = Directory.GetFiles(dir, "*.txt")
                             .Where(f => Path.GetFileName(f) != "manifest.txt").OrderBy(f => f);
        foreach (var f in files)
            foreach (var ds in Load(f))
            {
                if (!IntervalFor(ds.Name, out long lo, out long hi)) continue;
                var data = ds.Recs.ToArray();

                for (int w = 0; w < warmup; w++)
                {
                    var tmp = new List<long>();
                    FilterRange(data, lo, hi, tmp); sink += tmp.Count;
                }

                for (int r = 0; r < reps; r++)
                {
                    var output = new List<long>();        
                    long t0 = Stopwatch.GetTimestamp();
                    FilterRange(data, lo, hi, output);
                    long t1 = Stopwatch.GetTimestamp();
                    sink += output.Count;

                    int k = 0; bool ok = true;
                    foreach (var rec in data)
                        if (rec.Value >= lo && rec.Value <= hi)
                        {
                            if (k >= output.Count || output[k] != rec.Id) { ok = false; break; }
                            k++;
                        }
                    if (!ok || k != output.Count) { rejected++; continue; }

                    sb.Append($"cs,{data.Length},{ds.Name},{r},{(long)((t1 - t0) * nsPerTick)},{output.Count},true\n");
                }
            }
        Directory.CreateDirectory(Path.GetDirectoryName(csvPath)!);
        File.WriteAllText(csvPath, sb.ToString());
        Console.Error.WriteLine($"odrzucone próby: {rejected}");
        if (sink == -1) Console.WriteLine();
    }
}