uses Generics.Collections, Generics.Defaults;
type
    TCount = record
        n, cnt: integer;
    end;
function CompareCount(const Left, Right: TCount): longint;
begin
    CompareCount := Right.cnt - Left.cnt;
end;
var
    infile: text;
    n: integer;
    counter: array [100..999] of TCount;
begin
    if ParamCount < 1 then begin
        writeln('Please filename');
        halt(1);
    end;

    assign(infile, ParamStr(1));
    reset(infile);

    while not eof(infile) do begin
        read(infile, n);
        counter[n].n := n;
        counter[n].cnt := counter[n].cnt + 1;
    end;

    specialize TArrayHelper<TCount>.Sort(
        counter,
        specialize TComparer<TCount>.Construct(@CompareCount)
    );

    writeln(counter[100].n * counter[101].n * counter[102].n);

    n := 100;
    while (counter[n].n <> 0) do n := n + 1;

    writeln(counter[n - 1].n * counter[n - 2].n * counter[n - 3].n);
end.
