# 
# 
def main():
    items = itemsStored()

    choices(items)



def itemsStored():
    StoredItems = []
   
    return StoredItems


def choices(items):

    print('''
        1. Add items
        2. Remove items
        3. Show items
        4. Quit 
          ''')

    while True:
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print('invalid option')
            continue

        match choice:
            case 1:
                addItems(items)
            case 2:
                removeItems(items)
            case 3:
                showItems(items)
            case 4:
                # quit(items)
                
                print('Do you want to quit (Y/N)')
                while True:
                    try:
                        q = input().capitalize()
                        val = q[0]

                        if val == "N":
                            choices(items)

                        elif val =='Y':

                            print('bye bye')
                            break
                    except ValueError:
                        print('input the correct value') #this facker is not showing fix it beah
                break

def showItems(items):
    try:
        if items == []:
            print('list is empty')
        else:
            num =1
            for item in items:
                print(f'{num}. {item}')
                num += 1
    except:
        print('Error try again')

def addItems(items):
    added = items
    
    while True:
            added.append(input('Enter the items you want to add: \n'))
            
            return added
    # except:
    #     print('error')

def removeItems(items):
    removed = items
    try:
        while True:
            index = int(input('Enter the item you want to remove: \n'))-1
        
            removed.pop(index)
            return removed
    except:
        print('Error or Invalid ')


main()