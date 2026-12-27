a = [{}]

a.append({"id":6,"name":"behdad"})

for i in a:
    if i.get("id") == 6:
        print(i)