
dna = "ATGCGCGCATAT"

a = dna.count("A")
t = dna.count("T")
g = dna.count("G")
c = dna.count("C")

total = len(dna)

gc_content = round(((g + c) / total) * 100, 2)
at_content = round(((a + t) / total) * 100, 2)

print("DNA ANALYSIS REPORT")
print("-------------------")
print("Sequence:", dna)
print("Length:", total)
print("A:", a)
print("T:", t)
print("G:", g)
print("C:", c)
print("GC Content:", gc_content, "%")
print("AT Content:", at_content, "%")
