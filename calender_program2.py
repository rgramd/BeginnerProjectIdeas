year = eval(input("Enter the year: "))
for m in range(1,13):
    q = 1
    if m == 1 or m == 2:
        j = (year - 1) // 100
        k = (year - 1) % 100
        h = (q + (26 * (m + 13) // 10) + k + (k // 4) + (j // 4) + 5 * j) % 7
    else:
       j = year // 100
       k = year % 100
       h = (q + (26 * (m + 1) // 10) + k + (k // 4) + (j // 4) + 5 * j) % 7
    if h == 0 :
        h = 7
    match m:
        case 1:
            month = "January"
        case 2:
            month = "February"
            if year % 4 == 0 or year % 4 == 0 and year % 400 == 0:
                endday = 29
            else:
                endday = 28 
        case 3:
            month = "March"
        case 4:
            month = "April"
        case 5:
            month = "May"
        case 6:
            month = "June"
        case 7:
            month = "July"
        case 8:
            month = "August"
        case 9:
            month = "September"
        case 10:
            month = "October"
        case 11:
            month = "November"
        case 12:
            month = "December"
    print("\t\t", month, year)
    print()

    print('S\tM\tT\tW\tT\tF\tS')
    print("\t" * (h - 1),1, end = '\t')
    i = 1
    if m in [1, 3, 5, 7, 8, 10, 12]:
        endday = 31
    elif m in [4, 6, 9, 11]:
        endday = 30
    for i in range (1,endday):
        if (i + h) % 7 != 1:
             print(i + 1, end = '\t')
        else:
            print()
            print(i + 1, end = '\t')
        i = i + 1
    print()
    print()
    m = m + 1   
   

            
        
