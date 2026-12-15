using Xunit;
using static Liczby_w_przedziale_cs.Tests.H;

namespace Liczby_w_przedziale_cs.Tests;

[Trait("Category", "Negative")]
public class NegativeTests
{
    [Fact]
    public void InvalidInterval_LoGreaterThanHi_Rejected()
    {
        var output = new List<long>();
        Assert.False(Program.FilterRange(R((1, 5)), 10, 1, output));
        Assert.Empty(output);
    }

    [Fact]
    public void Load_MissingFile_Throws() =>
        Assert.ThrowsAny<IOException>(() => Program.Load("this_file_does_not_exist_12345.txt"));

    [Theory]
    [InlineData("abc,5")]     // id nie jest liczba
    [InlineData("3,x")]       // value nie jest liczba
    [InlineData(",7")]        // puste id
    [InlineData("4,")]        // puste value
    public void Load_NonNumericField_ThrowsFormatException(string badLine)
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: Half_Boundary\n1,50\n" + badLine + "\n");
        Assert.Throws<FormatException>(() => Program.Load(td.At("d.txt")));
    }

    [Fact]
    public void Load_NumberTooLarge_ThrowsOverflowException()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: Half_Boundary\n6,99999999999999999999\n");
        Assert.Throws<OverflowException>(() => Program.Load(td.At("d.txt")));
    }

    [Fact]
    public void Load_EmptyFile_NoDatasets()
    {
        using var td = new TempDir();
        td.Write("d.txt", "");
        Assert.Empty(Program.Load(td.At("d.txt")));
    }

    [Fact]
    public void Load_HeaderWithoutDatasetKeyword_Ignored()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# komentarz\n1,2\n");
        Assert.Empty(Program.Load(td.At("d.txt")));
    }

    [Theory]
    [InlineData("None_Banana")]
    [InlineData("")]
    [InlineData("boundary")]            // wielkosc liter ma znaczenie
    public void IntervalFor_UnknownName_False(string name) =>
        Assert.False(Program.IntervalFor(name, out _, out _));

    [Fact]
    public void Main_MissingDataDirectory_Throws() =>
        Assert.ThrowsAny<IOException>(() => RunMain("no_such_dir_98765", "1", "x.csv"));

    [Fact]
    public void Main_NonNumericReps_Throws()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Boundary\n1,2\n");
        Assert.Throws<FormatException>(() => RunMain(td.DirPath, "abc", td.At("o.csv")));
    }

    [Fact]
    public void Main_CsvParentIsFile_Throws()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Boundary\n1,2\n");
        string bad = Path.Combine(td.At("d.txt"), "o.csv");        // "folder" nadrzedny jest plikiem
        Assert.ThrowsAny<IOException>(() => RunMain(td.DirPath, "1", bad));
    }

    [Fact]
    public void Main_MalformedDataFile_Throws()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Boundary\nabc,2\n");
        Assert.Throws<FormatException>(() => RunMain(td.DirPath, "1", td.At("o.csv")));
    }

    [Fact]
    public void Main_EmptyDirectory_OnlyHeader()
    {
        using var td = new TempDir();
        string data = Path.Combine(td.DirPath, "data");
        Directory.CreateDirectory(data);
        RunMain(data, "1", td.At("o.csv"));
        Assert.Single(File.ReadAllLines(td.At("o.csv")));
    }

    [Fact]
    public void Main_ZeroReps_OnlyHeader()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Boundary\n1,2\n");
        RunMain(td.DirPath, "0", td.At("o.csv"));
        Assert.Single(File.ReadAllLines(td.At("o.csv")));
    }

    [Fact]
    public void Main_UnknownIntervalSkipped_NoRows()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Banana\n1,2\n");
        RunMain(td.DirPath, "3", td.At("o.csv"));
        Assert.Single(File.ReadAllLines(td.At("o.csv")));          // tylko naglowek
    }
}
