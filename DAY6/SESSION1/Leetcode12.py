# Integer to Roman
class intToromanConverter:
    def int_to_Roman(self,num):
        roman_values=['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
        integer=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
        roman_equal=""
        for i in range(len(integer)):
            while num>=integer[i]:
                roman_equal+=roman_values[i]
                num-=integer[i]
        return roman_equal
    
# Main

conv=intToromanConverter()
a=conv.int_to_Roman(3749)
print(a)
