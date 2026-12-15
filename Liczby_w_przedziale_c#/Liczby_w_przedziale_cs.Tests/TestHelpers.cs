namespace Liczby_w_przedziale_cs.Tests;

// Typy Rec, Dataset i Program sa w programie glownym (global namespace, internal);
// widac je dzieki InternalsVisibleTo dodanemu w .csproj programu.

public sealed class TempDir : IDisposable
{
    public string DirPath { get; }

    public TempDir()
    {
        DirPath = Path.Combine(Path.GetTempPath(), "lwp_test_" + Guid.NewGuid().ToString("N"));
        Directory.CreateDirectory(DirPath);
    }

    public string At(string name) => Path.Combine(DirPath, name);

    public void Write(string name, string text) => File.WriteAllText(At(name), text);

    public void Dispose()
    {
        try { Directory.Delete(DirPath, true); } catch { /* sprzatanie best-effort */ }
    }
}

internal static class H
{
    public static Rec[] R(params (long id, long value)[] items) =>
        items.Select(x => new Rec(x.id, x.value)).ToArray();

    public static List<long> Run(Rec[] data, long lo, long hi)
    {
        var output = new List<long>();
        Program.FilterRange(data, lo, hi, output);
        return output;
    }

    // Wywoluje caly program tak, jak z wiersza polecen: Main(dir, reps, csv)
    public static void RunMain(params string[] args) => Program.Main(args);
}
