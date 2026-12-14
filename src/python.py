# Kullanıcıya kaç tane komut gireceğini soruyoruz 
tekrar = int(input("Kaç komut gireceksiniz? ")) 

# Girilen komutlarımızı saklayacak bir liste oluşturduk
komutlar = [ ]


# Kullanıcıdan aldığımız değer kadar döngüyü çalıştırıyoruz
for i in range (tekrar):
    komut1 = input("Komut Giriniz: ")
    komutlar.append(komut1)


# AKÜMÜLATÖR(ACC) ve PROGRAM COUNTER(PC)'a başlangıç değerleri atadık 
acc = 0
pc = 0


# Her komutun yapacağı işlem için fonksiyonlar oluşturduk
def LOAD(deger):
    acc = deger
    return acc
  

def ADD(acc,deger):
     acc = acc + deger
     return acc


def SUB(acc,deger):
     acc = acc - deger
     return acc

def MUL(acc,deger):
     acc = acc*deger
     return acc


def HALT():
    print("Program durduruldu")
    return


print("Komutlarimiz şunlar: " )


# Girilen komuta ve değere göre komutları parçaladık ve istenen işlemi yaparak her adımda PC ve ACC değerlerini ekrana yazdırdık 

while pc < len(komutlar):
    komut = komutlar[pc]
    parcalar = komut.split()
    print(komut )
    
    if parcalar[0] == "LOAD" :
         acc = LOAD(int(parcalar[1]))

    elif parcalar[0] == "ADD":
        acc = ADD(acc,int(parcalar[1]))

    elif parcalar[0] == "SUB":
          acc = SUB(acc,int(parcalar[1])) 

    elif parcalar[0] == "MUL":
        acc= MUL(acc,int(parcalar[1]))

    elif parcalar[0] == "HALT":
         
         print("PC:", pc, "| Akümülatör:", acc)
         HALT()
         break

    print("PC:", pc, "| Akümülatör:", acc)
    pc += 1
