from enum import nonmember


def readFromFile():
    file = None
    try:
        file = open("Firms.txt", "r", encoding="utf-8")

        listOfCompanies = []
        listOfTypeOfCompanies = []
        listOfProfitOfCompanies = []
        listOfCostsOfCompanies = []
        listOfTheFinalBudget = []
        avarageBudget=0

        lines = file.readlines()
        i = 0
        while i<len(lines):

            start=0
            counter = 0
            j=0
            while start<len(lines[i]) and j<len(lines[i]) and lines!="\n" :
                if lines[i][j]==" ":
                    counter+=1
                    if counter==1:
                        listOfCompanies.append(lines[i][start:j])
                        start=j+1
                    elif counter==2:
                        listOfTypeOfCompanies.append(lines[i][start:j])
                        start=j+1
                    elif counter==3:
                        listOfProfitOfCompanies.append(lines[i][start:j])
                        listOfCostsOfCompanies.append(lines[i][j+1::])
                        break
                if j >= len(lines[i]):
                    break
                j+=1
            i+=1
        sum = 0
        counter = 0
        for i in range(len(listOfCompanies)):


            listOfTheFinalBudget.append(int(listOfProfitOfCompanies[i]) - int(listOfCostsOfCompanies[i]))
            if listOfTheFinalBudget[i]>0:
                sum+=listOfTheFinalBudget[i]
                counter+=1
        avarageBudget=sum/counter
        print(listOfTheFinalBudget)
        firms = {}
        for i in range(len(listOfCompanies)):
            firms[listOfCompanies[i]] = listOfTheFinalBudget[i]
        lastBadget = {"Avarage_budget": avarageBudget}
        lastVersion = [firms, lastBadget]
        print(lastVersion)



    except FileNotFoundError:
        print("Файл не найден")
    finally:
        if file is not None:
            print("Файл закрыт")
            file.close()


def lab3Task4():
    readFromFile()

def main():
    lab3Task4()
if __name__ == "__main__":
    main()