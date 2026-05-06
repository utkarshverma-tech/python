l1 = ("utkarsh","shivansh","rohit","shivam")
print(type(l1))
# hamlog tuple ke under ki value ko change nahi kar sakte

# ek aur method hai tuple ka jiska naam hai count() ye method hame ye batata hai ki hamne jo value di hai wo tuple ke under kitni baar aayi hai

l1 = [ 3,3,3,4,2,5,3,1,41,4,41,421,14,21]
print(l1.count(3) )

# ek aur method hai tuple ka jiska naam hai index() ye method hame ye batata hai ki hamne jo value di hai wo tuple ke under kis index par hai   
l1 =[ 7,5,4,3,2,4,5,6,7,8,8,9,5]
print(l1.index(3)) #hai kyunki tuple immutable hota hai
# lekin ham tuple ke under ki value ko access