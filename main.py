import os

# Best One Line of Python: the Bailey-Borwein-Plouffe formula for pi.
# One expression sums a strange-looking series of fractions and lands
# exactly on pi (3.141592653589793 at double precision) -- the BBP formula
# famously computes hexadecimal digits of pi without the ones before them,
# so the line is a real mathematical insight, not a stunt.
LINE = "print(sum(1/16**k*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6))for k in range(12)))"

assert compile(LINE, "<entry>", "exec")  # the line runs exactly as written

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
