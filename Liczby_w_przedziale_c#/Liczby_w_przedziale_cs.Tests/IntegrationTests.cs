using System.Globalization;
using System.Text;
using Xunit;
using static Liczby_w_przedziale_cs.Tests.H;

namespace Liczby_w_przedziale_cs.Tests;

// Testy, ktore zmieniaja katalog roboczy, nie moga isc rownolegle z innymi.
[CollectionDefinition("Cwd", DisableParallelization = true)]
public class CwdCollection { }

[Trait("Category", "Integration")]
public class IntegrationTests
{
    [Fact]
    public void FileToFilter_Pipeline()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: Half_Boundary\r\n957,-8532\r\n1,1\r\n2,100\r\n3,50\r\n4,101\r\n");

        var sets = Program.Load(td.At("d.txt"));

        Assert.Single(sets);
        Assert.True(Program.IntervalFor(sets[0].Name, out long lo, out long hi));
        Assert.Equal(new long[] { 1, 2, 3 }, Run(sets[0].Recs.ToArray(), lo, hi));
    }

    [Fact]
    public void LargeGeneratedFile_ExpectedHits()
    {
        using var td = new TempDir();
        var sb = new StringBuilder("# Dataset: Low_Boundary\n");
        for (int i = 0; i < 1000; i++) sb.Append(1000 + i).Append(',').Append(i).Append('\n');
        td.Write("data_1000.txt", sb.ToString());

        var sets = Program.Load(td.At("data_1000.txt"));

        Assert.Equal(1000, sets[0].Recs.Count);
        var r = Run(sets[0].Recs.ToArray(), 1, 100);      // wartosci 1..100 -> id 1001..1100
        Assert.Equal(100, r.Count);
        Assert.Equal(1001, r[0]);
        Assert.Equal(1100, r[^1]);
    }

    [Fact]
    public void Main_ProducesCorrectCsv()
    {
        using var td = new TempDir();
        td.Write("data_a.txt",
            "# Dataset: None_Boundary\n1,500\n2,-3\n" +
            "# Dataset: Half_Boundary\n10,1\n11,100\n12,101\n13,0\n" +
            "# Dataset: All_Single\n20,5\n21,5\n");
        td.Write("data_b.txt", "# Dataset: Low_Negative\n30,-100\n31,-1\n32,0\n33,-101\n");
        td.Write("manifest.txt", "data_a.txt;123\ndata_b.txt;456\n");     // ma byc pominiety

        const int reps = 3;
        RunMain(td.DirPath, reps.ToString(), td.At("out.csv"));

        var lines = File.ReadAllLines(td.At("out.csv"));
        Assert.Equal("lang,size,dataset,rep,time_ns,result_count,correct", lines[0]);
        Assert.Equal(1 + 4 * reps, lines.Length);

        var expected = new Dictionary<string, (int size, int hits)>
        {
            ["None_Boundary"] = (2, 0), ["Half_Boundary"] = (4, 2),
            ["All_Single"] = (2, 2),    ["Low_Negative"] = (4, 2),
        };
        var seen = new Dictionary<string, int>();
        foreach (var line in lines.Skip(1))
        {
            var c = line.Split(',');
            Assert.Equal(7, c.Length);
            Assert.Equal("cs", c[0]);
            Assert.True(expected.ContainsKey(c[2]));
            Assert.Equal(expected[c[2]].size, int.Parse(c[1], CultureInfo.InvariantCulture));
            Assert.Equal(expected[c[2]].hits, int.Parse(c[5], CultureInfo.InvariantCulture));
            Assert.True(long.Parse(c[4], CultureInfo.InvariantCulture) >= 0);
            seen[c[2]] = seen.GetValueOrDefault(c[2]) + 1;
        }
        foreach (var key in expected.Keys) Assert.Equal(reps, seen[key]);
    }

    [Fact]
    public void Main_CreatesMissingResultsFolder()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Boundary\n1,2\n");
        string csv = Path.Combine(td.DirPath, "results", "nested", "o.csv");   // folderow jeszcze nie ma
        Assert.False(Directory.Exists(Path.GetDirectoryName(csv)));

        RunMain(td.DirPath, "2", csv);

        Assert.True(File.Exists(csv));
        Assert.Equal(3, File.ReadAllLines(csv).Length);                          // naglowek + 2 proby
    }

    [Fact]
    public void Main_EmptyFile_OnlyHeader()
    {
        using var td = new TempDir();
        td.Write("data_empty.txt", "");
        RunMain(td.DirPath, "2", td.At("out.csv"));
        Assert.Single(File.ReadAllLines(td.At("out.csv")));
    }
}

[Collection("Cwd")]
[Trait("Category", "Integration")]
public class DefaultPathsTests
{
    [Fact]
    public void Main_DefaultPaths_RelativeToWorkingDirectory()
    {
        // Bez argumentow program szuka <cwd>/../../../../../Data i zapisuje ../../../../../Results/times_cs.csv
        // (cwd to w praktyce bin/Release/net10.0 w folderze projektu).
        using var td = new TempDir();
        string root = td.DirPath;
        string cwd = Path.Combine(root, "a", "b", "c", "d", "e");
        Directory.CreateDirectory(cwd);
        Directory.CreateDirectory(Path.Combine(root, "Data"));
        File.WriteAllText(Path.Combine(root, "Data", "data_x.txt"),
            "# Dataset: Half_Boundary\n1,5\n2,500\n3,100\n");

        string old = Directory.GetCurrentDirectory();
        try
        {
            Directory.SetCurrentDirectory(cwd);
            Program.Main(Array.Empty<string>());
        }
        finally
        {
            Directory.SetCurrentDirectory(old);
        }

        var lines = File.ReadAllLines(Path.Combine(root, "Results", "times_cs.csv"));
        Assert.Equal(1 + 200, lines.Length);                   // domyslnie 200 powtorzen
        var c = lines[1].Split(',');
        Assert.Equal("Half_Boundary", c[2]);
        Assert.Equal("2", c[5]);
    }
}
