using Xunit;
using static Liczby_w_przedziale_cs.Tests.H;

namespace Liczby_w_przedziale_cs.Tests;

[Trait("Category", "Unit")]
public class UnitTests
{
    [Fact]
    public void Example_FromTask() =>
        Assert.Equal(new long[] { 10, 20 }, Run(R((10, 2), (20, 5), (30, 8)), 2, 5));

    [Theory]
    [InlineData(0, false)]
    [InlineData(1, true)]     // dolna granica nalezy do przedzialu
    [InlineData(2, true)]
    [InlineData(99, true)]
    [InlineData(100, true)]   // gorna granica nalezy do przedzialu
    [InlineData(101, false)]
    public void Boundaries_1_To_100(long value, bool expectedHit) =>
        Assert.Equal(expectedHit ? 1 : 0, Run(R((1, value)), 1, 100).Count);

    [Fact]
    public void SingleElementInterval_ExactValueOnly() =>
        Assert.Equal(new long[] { 2, 4 }, Run(R((1, 4), (2, 5), (3, 6), (4, 5)), 5, 5));

    [Fact]
    public void NegativeNumbers() =>
        Assert.Equal(new long[] { 2, 3, 4 },
            Run(R((1, -101), (2, -100), (3, -50), (4, -1), (5, 0)), -100, -1));

    [Fact]
    public void IntervalSpanningZero() =>
        Assert.Equal(new long[] { 1, 2, 3 }, Run(R((1, -2), (2, 0), (3, 2), (4, 3)), -2, 2));

    [Fact]
    public void EmptyInput_EmptyResult() =>
        Assert.Empty(Run(Array.Empty<Rec>(), 1, 100));

    [Fact]
    public void NoHits_EmptyResult() =>
        Assert.Empty(Run(R((1, 500), (2, -500)), 1, 100));

    [Fact]
    public void AllHits() =>
        Assert.Equal(new long[] { 1, 2, 3 }, Run(R((1, 10), (2, 20), (3, 30)), 0, 100));

    [Fact]
    public void HalfHits() =>
        Assert.Equal(new long[] { 1, 3 }, Run(R((1, 10), (2, 500), (3, 20), (4, -500)), 0, 100));

    [Fact]
    public void InputOrderPreserved_UnsortedIds() =>
        Assert.Equal(new long[] { 900, 3, 500, 42 },
            Run(R((900, 5), (3, 6), (500, 7), (42, 8)), 5, 8));

    [Fact]
    public void ReturnsIds_NotValues() =>
        Assert.Equal(new long[] { 777 }, Run(R((777, 2)), 2, 2));

    [Fact]
    public void DuplicateValues_AllReturned() =>
        Assert.Equal(new long[] { 1, 2, 3 }, Run(R((1, 5), (2, 5), (3, 5)), 5, 5));

    [Fact]
    public void ExtremeInt64Values()
    {
        var d = R((1, long.MinValue), (2, 0), (3, long.MaxValue));
        Assert.Equal(new long[] { 1, 2, 3 }, Run(d, long.MinValue, long.MaxValue));
        Assert.Equal(new long[] { 3 }, Run(d, long.MaxValue, long.MaxValue));
        Assert.Equal(new long[] { 1 }, Run(d, long.MinValue, long.MinValue));
    }

    [Fact]
    public void FilterRange_ReturnsTrueForValidInterval() =>
        Assert.True(Program.FilterRange(R((1, 1)), 1, 1, new List<long>()));

    [Theory]
    [InlineData("None_Boundary", 1, 100)]
    [InlineData("Low_Boundary", 1, 100)]
    [InlineData("Half_Negative", -100, -1)]
    [InlineData("All_Single", 5, 5)]
    public void IntervalFor_KnownTypes(string name, long expLo, long expHi)
    {
        Assert.True(Program.IntervalFor(name, out long lo, out long hi));
        Assert.Equal((expLo, expHi), (lo, hi));
    }

    [Fact]
    public void Load_TwoDatasets()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset: None_Boundary\n1,10\n2,-20\n# Dataset: All_Single\n3,5\n");

        var s = Program.Load(td.At("d.txt"));

        Assert.Equal(2, s.Count);
        Assert.Equal("None_Boundary", s[0].Name);
        Assert.Equal(2, s[0].Recs.Count);
        Assert.Equal(new Rec(2, -20), s[0].Recs[1]);
        Assert.Equal("All_Single", s[1].Name);
        Assert.Single(s[1].Recs);
    }

    [Fact]
    public void Load_CrlfBlankLinesAndSpaces()
    {
        using var td = new TempDir();
        td.Write("d.txt", "# Dataset:   Half_Boundary  \r\n\r\n 1 , 10 \r\n2,20\r\n");

        var s = Program.Load(td.At("d.txt"));

        Assert.Single(s);
        Assert.Equal("Half_Boundary", s[0].Name);
        Assert.Equal(2, s[0].Recs.Count);
        Assert.Equal(new Rec(1, 10), s[0].Recs[0]);
    }

    [Fact]
    public void Load_SkipsLineWithoutCommaAndRecordBeforeHeader()
    {
        using var td = new TempDir();
        td.Write("d.txt", "5,10\n# Dataset: Half_Boundary\n1,50\n2\n3,60\n");

        var s = Program.Load(td.At("d.txt"));

        Assert.Single(s);
        Assert.Equal(new long[] { 1, 3 }, s[0].Recs.Select(r => r.Id).ToArray());
    }
}
