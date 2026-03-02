' Task 1 '
"""try:
   def cemi(): 
    cem=0
    a = int(input('eded daxil et:'))
    while a != -1:
        cem = cem + a
        a = int(input('eded daxil et:'))
    if cem % 2 == 0:
        print('cemi cutdur')
    else:
        print('cemi tekdir')
   cemi()    
except:
    print('duzgun daxil edin')"""
'task 10 '
"""def kok(a):
    k = 1
    while a > 10 **k:
     k = k + 1
    if (a % 10 + a // 10**(k-1))**1/2 > 3:
        return True
    else:
        return False
try:     
 a = int(input('eded daxil et:'))
 if a >= 100:
    if kok(a):
        print(' 3 den boyuk')
    else:
        print(' 3 den boyuk deyil')
 else:
     print('duzgun daxil edin')
except:
    print('duzgun daxil edin')"""    
' task 11'
"""def sadelik(b,c):
    while b != c:
        if b > c:
            b = b - c
        else:
            c = c - b
    if b == 1:
     return True
    else:
     return False
try:
 b , c = map(int,input('ededleri daxil edin:').split())
 if sadelik(b,c):
    print(f'{b} ve {c} qarşılıqlı sadə ədədlərdir')
 else:
    print(f'{b} ve {c} qarşılıqlı sadə ədədlər deyil')
except:
    print('duzgun daxil edin')"""    
'task 12'
"""def sade(a):
    c=a
    while a > 0:
       if a > 1: 
        k = 0
        for i in range(2,a):
            if a % i == 0:
                return f'{c}sade deyil'
        a = a // 10
       else:
           return f'{c}sade deyil'
    return f'{c} hiper-sadedir'
try:
 a = int(input('eded daxil et:'))
 print(sade(a))
except:
    print('duzgun daxil edin')"""
' task 13'
"""def ebob(b,c):
    while b != c:
        if b > c:
            b = b - c
        else:
            c = c - b
    return b
def ekob(b,c):
    return b*c/ebob(b,c)
b , c = map(int,input('ededleri daxil edin:').split())
print(f'ebob({b},{c})={ebob(b,c)}')
print(f'ekob({b},{c})={int(ekob(b,c))}') """     
      
' Task 14 '
"""def sira(a , b , c):
 if a > b:
        evez_edici = a
        a = b
        b = evez_edici
 if a > c:
        evez_edici = a
        a = c
        c = evez_edici
 if b > c:
        evez_edici = b
        b = c
        c = evez_edici
 return a,b,c
a , b , c = map(int,input('ededleri daxil edin:').split())
print(*sira(a , b , c))"""

' task 15'
"""def ebob(M , N):
        while M != N:
            if M > N:
                M = M - N
            else:
                N = N - M
        return M        
try:
    M , N = map(int,input('ededleri daxil edin:').split())
    print(f'kesr ->{M/ebob(M , N)}/{N/ebob(M , N)}')
except:
    print('duzgun daxil edin')"""    
'Task 16 '
"""try:
   def ters():
    a = int(input('ededi daxil edin:'))   
    ters_eded = 0
    while a > 0:
        ters_eded = ters_eded*10 + a % 10
        a = a // 10
    return ters_eded    
   print(f"{ters()} -> ededin tersi")
except:
    print('duzgun daxil edin')"""   
   
