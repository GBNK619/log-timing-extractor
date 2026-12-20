Scan the whole file as bytes with one strict pattern for the literal marker, 1-30 digits, and the literal unit.
Byte scanning avoids decoding errors and non-ASCII digit matches; longer digit runs cannot match.
Convert captures with Python integers for exact big sums, then print the total to the renamed output file.
