import os

TEXT = """```js
import{readFileSync as r,writeFileSync as w,readdirSync as d}from'node:fs';
for(const f of d('/input'))if(f.endsWith('.in')){
const ls=r('/input/'+f,'utf8').split('\\n');
if(ls.at(-1)==='')ls.pop();
const seen=new Set(),out=ls.length?[ls[0]]:[];
for(let i=1;i<ls.length;i++){const n=seen.size;seen.add(ls[i]);if(seen.size>n)out.push(ls[i])}
w('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'')}
```

Correctness: header emitted once and never deduped; data rows compared as whole exact lines, first occurrence kept in order via Set. One trailing empty line (final newline) is popped; extra blank rows dedupe like data. CRLF stays intact because split is on \\n only, so \\r remains at line ends. Speed: one read, one split, O(n) Set pass, one join/write — no per-field parsing.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
