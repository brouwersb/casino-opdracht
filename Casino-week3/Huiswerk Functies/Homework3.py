factor = 5
def print_tafel_regel(i, factor):
    print(i, ' x ', factor, ' = ', i * factor)

for i in range(1, 11):
    print_tafel_regel(i, factor)