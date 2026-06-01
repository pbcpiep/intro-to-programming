# planning
# sales tax is 7.125%
# so that means every number would essentially be
# x = x+(x*0.07125)
# final price= starting+ (starting*tax)
# And on top of that they have ti pay another dollar as well
# So final price = 1.00 + (starting +(starting*tax))
# you only want to profit 1$ off each item and won't make $2 or more per item
# if starting <$1 then change starting to be less than 2 dollars total with tax included
pc = 1.23
def round(num:int) -> float:
    
fpc = 1.00 + (pc + (pc*0.07125))
print(fpc)
print(1.87+(1.87*0.07125))
fpc = round(fpc,2)
print(fpc)