robloxrivalsstat_dict = {'fair': 0,'features': 5,'people': 0,'gampass/dev products price': 0,}
print("the original dictionary :" + str(robloxrivalsstat_dict))

k = 5

res = 0

for key in robloxrivalsstat_dict:
    if robloxrivalsstat_dict[key] == k:
        res = res + 1

print("the frequency of k is :" + str(res))        
