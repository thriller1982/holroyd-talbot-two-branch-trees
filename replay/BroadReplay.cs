using System;
using System.IO;
using System.Numerics;

public static class BroadReplay
{
    const long U = 1000000;
    const int K = 420, NMax = 2731, BandSize = 400, BinScale = 256;
    static readonly double[][][] P = new double[NMax / BandSize + 1][][];
    static readonly double[][] A = new double[61][], C = new double[61][];

    static void Check(bool condition, string message)
    {
        if (!condition) throw new InvalidDataException(message);
    }

    static double[] Multiply(double[] left, double[] right)
    {
        var result = new double[left.Length + right.Length - 1];
        for (int i = 0; i < left.Length; i++)
            for (int j = 0; j < right.Length; j++) result[i + j] += left[i] * right[j];
        return result;
    }

    static double AsDyadic(BigInteger value, int exponent)
    {
        if (value.IsZero) return 0;
        int shift = Math.Max(0, (int)value.GetBitLength() - 53);
        return Math.ScaleB((double)(value >> shift), shift - exponent);
    }

    static void Initialize(int last)
    {
        // Use exact path coefficients, then save an exactly representable truncated
        // dyadic for each scale on which a fixed outer bridge may use this row.
        for (int e = 0; e < P.Length; e++) P[e] = new double[NMax + 1][];
        BigInteger[] prev = new BigInteger[K + 1], prev2 = new BigInteger[K + 1];
        for (int n = 0; n <= NMax; n++)
        {
            var next = new BigInteger[K + 1];
            next[0] = 1;
            if (n == 1) next[1] = 1;
            for (int k = 1; n >= 2 && k <= Math.Min(K, (n + 1) / 2); k++)
                next[k] = prev[k] + prev2[k - 1];
            for (int e = n / BandSize; e <= Math.Min((n + 11) / BandSize, P.Length - 1); e++)
            {
                var values = new double[K + 1];
                for (int k = 0; k <= Math.Min(K, (n + 1) / 2); k++)
                    values[k] = AsDyadic(next[k], e * BinScale);
                P[e][n] = values;
            }
            prev2 = prev;
            prev = next;
        }
        A[0] = C[0] = new double[] { 1 };
        for (int m = 1; m <= last; m++)
        {
            A[m] = Multiply(A[m - 1], new double[] { 1, 2 });
            C[m] = Multiply(C[m - 1], new double[] { 1, 1 });
        }
    }

    static double Dot(double[][] paths, double[] polynomial, int n, int r)
    {
        if (r < 0) return 0;
        var path = paths[n];
        int start = Math.Max(0, r - (n + 1) / 2), end = Math.Min(r, polynomial.Length - 1);
        if (start > end) return 0;
        // Exact path coefficients are unimodal, and dyadic truncation monotone.
        // Checking both ends proves the whole used slice is in normal range.
        if (!double.IsNormal(path[r - start]) || !double.IsNormal(path[r - end]))
            throw new InvalidDataException($"abnormal path slice: {n} {r} {start} {end}");
        double value = 0;
        for (int i = start; i <= end; i++) value += polynomial[i] * path[r - i];
        if (!double.IsFinite(value)) throw new InvalidDataException("overflow in dot");
        return value;
    }

    static double[] Marker(int d)
    {
        var result = new double[d + 1];
        for (int k = 1; k <= d; k++) result[k] = C[d][k] * ((1UL << k) - 1);
        return result;
    }

    sealed class Geometry
    {
        public readonly double[] V00, V10, V01, V11, L0, L1, R0, R1;
        public Geometry(int a, int b)
        {
            V00 = A[a + b];
            V10 = Multiply(C[a], A[b]);
            V01 = Multiply(A[a], C[b]);
            V11 = C[a + b];
            var left = Marker(a - 1);
            var right = Marker(b - 1);
            L0 = Multiply(left, A[b]);
            L1 = Multiply(left, C[b]);
            R0 = Multiply(right, A[a]);
            R1 = Multiply(right, C[a]);
        }
    }

    static long Lo(long num, long den) => checked(num * U / den);
    static long Hi(long num, long den) => checked((num * U + den - 1) / den);
    static long MulHi(long a, long b) => checked((a * b + U - 1) / U);
    static long PowerHi(long a, int n)
    {
        long result = U;
        for (int i = 0; i < n; i++) result = MulHi(result, a);
        return result;
    }
    static long Ratio(double num, double den, bool upper)
    {
        double value = num / den;
        if (!(value >= 0 && value < 5) || (num > 0 && !double.IsNormal(value)))
            throw new InvalidDataException("ratio outside normal arithmetic bounds");
        long rounded = (long)(U * value);
        return upper ? rounded + 2 : Math.Max(0, rounded - 1);
    }

    static double WithSpacer(double[][] paths, double[] polynomial, int n, int r, int s)
    {
        int length = n - 8 - s, rank = r - 2 - s;
        return Dot(paths, polynomial, length, rank) + Dot(paths, polynomial, length, rank - 1);
    }

    static (long chargeLimit, bool terminal) Required(int m, int n, int r, Geometry g, double[][] paths)
    {
        int order = n + 2 * m;
        double v0 = Dot(paths, g.V00, n - 2, r - 1);
        double v1 = Dot(paths, g.V10, n - 3, r - 2);
        double v2 = Dot(paths, g.V01, n - 3, r - 2);
        double v3 = Dot(paths, g.V11, n - 4, r - 3);
        double v = v0 + v1 + v2 + v3;
        double j = Dot(paths, g.V00, n - 4, r - 2) + Dot(paths, g.V10, n - 5, r - 3)
                 + Dot(paths, g.V01, n - 5, r - 3) + Dot(paths, g.V11, n - 6, r - 4);
        double d = Dot(paths, g.V00, n - 6, r - 2) + Dot(paths, g.V00, n - 9, r - 3)
                 + Dot(paths, g.V00, n - 11, r - 4);
        double left = Dot(paths, g.L0, n - 4, r - 3) + Dot(paths, g.L1, n - 5, r - 4);
        double right = Dot(paths, g.R0, n - 4, r - 3) + Dot(paths, g.R1, n - 5, r - 4);
        double e = Math.Min(Math.Min(v1 + v3, v2 + v3), Math.Min(left, right));
        double pair = WithSpacer(paths, g.V00, n, r, 0) + WithSpacer(paths, g.V10, n, r, 1)
                    + WithSpacer(paths, g.V01, n, r, 1) + WithSpacer(paths, g.V11, n, r, 2);

        long eUpper = Ratio(e, v, true), jUpper = Ratio(j, v, true);
        long dLower = Ratio(d, v, false), pUpper = Ratio(pair, v, true);
        int slack = Math.Max(2*m + n-2 - (n-2)/3 - 6 - 2*(r-2), order - 8 - 3*(r-2));
        long lambda = slack > 0 ? Hi(r - 1, slack) : U;
        long reserve = lambda < U ? Lo(U - lambda, PowerHi(U + lambda, 6)) : 0;
        bool terminal = Ratio(e, v0, true) < reserve;
        long first = dLower > eUpper ? Lo(dLower - eUpper, eUpper) : 0;
        long numerator = checked((U - 2*jUpper)*(U - eUpper) - U*pUpper - (U - eUpper)*eUpper);
        long second = numerator > 0 && eUpper < U ? Lo(numerator, 2*(U-eUpper)*eUpper) : 0;
        return (Math.Min(first, second), terminal);
    }

    static long RawGamma(int a, int b, int n, int lo, int hi)
    {
        int m = a + b, order = n + 2*m, r = hi;
        long floor = U + Lo(1, 5*r);
        int visible = Math.Max(4*m+n-4*r-5, 2*(order-4*r+3)) - 2*(lo < 10 ? 4 : 3);
        if (visible > 0) floor = Math.Max(floor, Lo(visible, 2*r));
        long states = Math.Min(
            Math.Min(Lo(Math.Max(0, order-4*r+3), r), Lo(Math.Max(0, order-4*r+5-a), r-1)),
            Math.Min(Lo(Math.Max(0, order-4*r+5-b), r-1), Lo(Math.Max(0, order-4*r+7-m), r-2)));
        return Math.Max(floor, states);
    }

    sealed class Scan
    {
        public long Good, Bad, GoodRanks, BadRanks, Terminal, MaxGain, Shapes;
        public void Add(Scan row)
        {
            Good += row.Good; Bad += row.Bad; GoodRanks += row.GoodRanks;
            BadRanks += row.BadRanks; Terminal += row.Terminal; Shapes += row.Shapes;
            MaxGain = Math.Max(MaxGain, row.MaxGain);
        }
        public void CheckBand(int a, int b, int n, int lo, int hi, int depth, int first,
                              (long chargeLimit,bool terminal)[] rows, TextWriter output)
        {
            long gamma = RawGamma(a, b, n, lo, hi);
            long charge = Hi(gamma, gamma-U), limit = long.MaxValue;
            bool terminal = true;
            for (int r = lo; r <= hi; r++)
            {
                limit = Math.Min(limit, rows[r-first].chargeLimit);
                terminal &= rows[r-first].terminal;
            }
            if (terminal && charge < limit)
            {
                Good++; GoodRanks += hi-lo+1;
            }
            else if (depth < 2 && hi-lo >= 4)
            {
                int middle = (lo+hi)/2;
                CheckBand(a, b, n, lo, middle, depth+1, first, rows, output);
                CheckBand(a, b, n, middle+1, hi, depth+1, first, rows, output);
            }
            else
            {
                Bad++; BadRanks += hi-lo+1;
                if (!terminal) Terminal++;
                MaxGain = Math.Max(MaxGain, limit > U ? Hi(limit,limit-U) : 100*U);
                output.WriteLine($"{a+b} {a} {n} {lo} {hi} {(terminal?0:1)} {limit}");
            }
        }
    }

    public static void Run(int first, int last, string directory)
    {
        Check(4 <= first && first <= last && last <= 60, "argument range");
        Initialize(last);
        using var output = new StreamWriter(Path.Combine(directory, $"broad-export-{first}-{last}.txt"));
        using var counts = new StreamWriter(Path.Combine(directory, $"broad-counts-{first}-{last}.log"));
        var total = new Scan();
        var rows = new (long, bool)[K+1];
        for (int m = first; m <= last; m++)
        {
            var scan = new Scan();
            for (int a = 2; 2*a <= m; a++)
            {
                int b = m-a;
                var geometry = new Geometry(a, b);
                for (int n = 9; n <= Math.Min(NMax, 46*m-1); n++)
                {
                    int rStar = (m+(n+2)/3)/2, lo = Math.Max(7, Math.Max((2*m+2)/3+1, 2*(n+2*m)/13+1));
                    int hi = Math.Min(rStar, 7*m-1);
                    if (rStar > n+2 || lo > hi) continue;
                    Check(n >= 13, "unexpected short bridge");
                    scan.Shapes++;
                    var paths = P[n/BandSize];
                    for (int r = lo; r <= hi; r++) rows[r-lo] = Required(m, n, r, geometry, paths);
                    scan.CheckBand(a,b,n,lo,hi,0,lo,rows,output);
                }
            }
            total.Add(scan);
            string line = $"{m} intervals {scan.Good} {scan.Bad} layers {scan.GoodRanks} {scan.BadRanks} terminal {scan.Terminal} max-g {scan.MaxGain}";
            counts.WriteLine(line); counts.Flush(); output.Flush(); Console.WriteLine(line);
        }
        string summary = $"certified {total.Good} unclosed {total.Bad} layers {total.GoodRanks} {total.BadRanks} terminal {total.Terminal} max-g {total.MaxGain}";
        counts.WriteLine(summary); Console.WriteLine(summary); Console.WriteLine($"shapes {total.Shapes}");
    }
}

