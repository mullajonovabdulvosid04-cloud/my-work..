#car_0 = {'model':'ferrari','rang':'qizil'}
#print(car_0['model'])




#lugat = {"snow":"qor","pen":"ruchka"}
#print(lugat)
#lugat["olcha"] = 1211212
#print(lugat)

student_age = {}

#for i in range(3):
    #name = input("student name: ")
    #age = int(input("student age: "))
    #student_age[name] = age

#print(student_age)


#meva_narxlar = {"olma":5000,"banan":20000}
#print(meva_narxlar)
#del meva_narxlar["olma"]
#print(meva_narxlar)

buyum = input("Buyum kiriting:")

if buyum in Buyumlar_soni:
    del Buyumlar_soni[buyum]
    print(f"{buyum} o'chirildi")

print(Buyumlar_soni)

