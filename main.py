#!/usr/bin/env python3
"""Emit the entry for the Fastest CSV Dedupe Sprint in Node.

The judged text is one complete Node program, main.mjs: a one-pass,
whole-line CSV dedupe that is byte-exact via latin1 (1 char = 1 byte,
so no UTF-8 decode/re-encode and no split array), scans with indexOf,
uses zero-copy slice keys with one Set probe per row, seeds the Set
with the header so it prints exactly once, ignores a single trailing
empty line (inner empty lines dedupe like any other row), tolerates
CRLF, keeps first occurrences in order, and writes one join with a
final newline. Empty input produces empty output.
"""

import os
import sys

ENTRY = r'''// main.mjs — one-pass whole-line dedupe, byte-exact via latin1
// (1 char = 1 byte; no UTF-8 decode/re-encode, no split array):
// indexOf scan, zero-copy slice keys, one Set probe/row, one join.
import{readFileSync,writeFileSync,mkdirSync,readdirSync}from'node:fs';
const f=readdirSync('/input').find(n=>n.endsWith('.in'));
const s=readFileSync('/input/'+f,'latin1');
let e=s.indexOf('\n'); if(e<0)e=s.length;
const header=s.slice(0,e-(e>0&&s[e-1]==='\r'?1:0)); // CRLF ok
const seen=new Set([header]),rows=s?[header]:[]; // header seeded, once
let r=e+1;
while(r<s.length){
 e=s.indexOf('\n',r); if(e<0)e=s.length;
 const l=e-(e>r&&s[e-1]==='\r'?1:0);
 if(l>r||e+1<s.length){ // else trailing empty line
  const row=s.slice(r,l),size=seen.size;
  seen.add(row);
  if(seen.size>size)rows.push(row); // first occurrence only
 }
 r=e+1;
}
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+f.slice(0,-3)+'.out',
 rows.length?rows.join('\n')+'\n':'','latin1');
'''

MAX_CHARS = 1000


def render():
    """Return the entry text, validated against the 1-1000 char gate."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length %d outside gate" % len(ENTRY))
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not ENTRY.endswith("\n"):
        raise ValueError("entry must end with a newline")
    for marker in ("'latin1'", "indexOf", "new Set([header])"):
        if marker not in ENTRY:
            raise ValueError("entry missing core mechanism %s" % marker)
    return ENTRY


def main():
    try:
        text = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
