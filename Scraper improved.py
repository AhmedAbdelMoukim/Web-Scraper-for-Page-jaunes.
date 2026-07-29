import openpyxl
import inspect
import csv
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
# instructions : 
# le fichier derniere_page.txt représente la derniere page ou le programme c'est arreté dans une wilaya
# changer la valeur a 1 quand vous selectionner une nouvel wilaya 
# pour selectionner la wilaya changez la ligne si dessous : 
informations_separator = ['Forme juridique', 'Effectif', 'Capital','Numéro_RC', 'Forme juridique' ,'ons ons']
wilaya_de_selection= 7


juridique = None
Effectif = None
Capital = None
Numéro_RC = None 
ons= None
Date= None


def make_valid_var_name(name):
    # Replace invalid characters with underscores
    return re.sub(r'\W|^(?=\d)', '_', name)
def is_variable_name_in_list(var, var_list):
    # Get the current frame
    frame = inspect.currentframe()
    try:
        # Get the variable name from the local variables in the caller's frame
        var_name = [name for name, value in frame.f_back.f_locals.items() if value is var]
        if var_name:
            return var_name[0] in var_list
        return False
    finally:
        del frame

def clean_information_juridique(div): 
    try :
        elements_inside_div = div.find_elements(By.XPATH,".//*")  
    except: 
        if isinstance(div, str):
            return div
        else :
            return " information indisponible "
    information_juridique = []
    for element in elements_inside_div:
        try :
            text = element.text
        except :
            print('')
           
        information_juridique.append(text)
    information_juridique_2 = list(set(string for string in information_juridique if '\n' not in string and string.strip()))
    information_juridique = list(set(string.strip() for string in information_juridique if string.strip()))
    information_juridique = set (information_juridique) - set(information_juridique_2)
    information_juridique = [item.replace('\n', '') for item in information_juridique]
    '.'.join(information_juridique)
    return information_juridique

def get_data_entreprise(entreprise):
    
    

    driver.get(entreprise)

    time.sleep(1)
    try :
        number_button =driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[2]/div/div[1]/div/div/button')
        driver.execute_script("arguments[0].scrollIntoView(true);", number_button)
        number_button.click()
    except:
        pass
    try:
        button = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[2]/div/div[2]/div/div/button')
        driver.execute_script("arguments[0].scrollIntoView(true);", button)
        button.click()
        
    except:
        try: 
            button = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[2]/div/div[2]/div/div/button')
            driver.execute_script("arguments[0].scrollIntoView(true);", button)
            button.click()
        except:    
            button = "Information indisponible"
    try:
        title_tag = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[2]/div/div[1]/p[1]')
    except:
        try:
            title_tag = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[2]/div/div[2]/p[1]')
        except:
            title_tag = "Information indisponible"
    try:
        address_tag= driver.find_element(By.XPATH, '//*[@id="app"]/main/div/div[2]/div[2]/div[1]/div[4]/p')
    except:
        address_tag = "Information indisponible"
    try:
        activities_tag = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[1]/div[5]/div[1]/div')
    except:
        activities_tag = "Information indisponible"
    try:
        secteur_tag = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[1]/div[5]/div[2]')
    except:
        secteur_tag = "Information indisponible"
    try :
        information_juridique_tag = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[1]/div[6]/div')
    except:
        try :
            information_juridique_tag = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[2]/div[2]/div[1]/div[5]/div')
        except:
            information_juridique_tag = "Information indisponible"         
        
    
    if isinstance(secteur_tag, str):
        secteur = secteur_tag
    else:
        secteur = secteur_tag.text

    if isinstance(activities_tag, str):
        activities = activities_tag
    else:
        activities = activities_tag.text

    if isinstance(address_tag, str):
        addresse = address_tag
    else:
        addresse = address_tag.text

    if isinstance(title_tag, str):
        titre = title_tag
    else:
        titre = title_tag.text

    if isinstance(button, str):
        Telephone = button
    else:
        Telephone = button.text

    informations_juridique = clean_information_juridique(information_juridique_tag)
    # print(informations_juridique)
    # print(Telephone)
    # print(activities)
    # print(addresse)
    # print(secteur)
    # print(titre)
    
    current_url = driver.current_url

    current_url =current_url.split('/')
    current_url.pop(4)

    current_url.pop(5)

    current_url[3]='entreprises'
    print (current_url)
    Back = '/'.join(current_url)
    driver.get(Back)
    time.sleep(2)
    return titre , addresse , secteur , Telephone , activities , informations_juridique,current_url

    #------------------------------- separator --------------------------------------------------

def process_data_and_assign_variables(data_string):
    extracted_vars = []
    data_string = re.sub(r'RC\s*:\s*Numéro', 'Numéro_RC', data_string)
    # Find all key-value pairs in the string
    pairs = re.findall(r'(\w+)\s*:\s*([\w\sà]+)', data_string)
    
    # Create a dictionary from the pairs
    values = {make_valid_var_name(key): value.strip() for key, value in pairs}    
    # Dynamically create variables
    for key, value in values.items():
        exec(f"{key} = '{value}'", globals())
        extracted_vars.append(key)
        # Print the variable and its value for confirmation
        print(f"{key} = {value}")
    
    return extracted_vars
    
    
     
    #------------------------------- separator -------------------------------------------------- 


driver = webdriver.Chrome()

driver.get("https://www.pagesmaghreb.com/")

wilaya = driver.find_element(By.XPATH, '//*[@id="regions"]/div/div[1]/div[{}]'.format(wilaya_de_selection))
driver.execute_script("arguments[0].scrollIntoView(true);", wilaya)


wilaya.click()

number_of_pages = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[4]/div[2]/div[1]/nav/div[2]/div[2]/span/a[11]')    

number_of_pages = int(number_of_pages.text)

try:
    workbook = openpyxl.load_workbook('donnees.xlsx')
except FileNotFoundError:
    workbook = openpyxl.Workbook()
    workbook.save('donnees.xlsx')

worksheet = workbook.active
with open('derniere_page.txt', 'r') as file:
    last_page = int(file.readline())  
    print(last_page)

for i in range(number_of_pages) :
    if i == 0 or i < int (last_page) : 
        continue
    

    next_page = driver.find_element(By.XPATH , '//*[@id="app"]/main/div/div[4]/div[2]/div[1]/nav/div[2]/div[2]/span/a[12]')
    next_page = next_page.get_attribute('href')
    print(next_page)

    list_entreprise = driver.find_element(By.XPATH,'//*[@id="app"]/main/div/div[4]/div[2]/div[1]')
    entreprise_blocs = list_entreprise.find_elements(By.XPATH , './*')
    entreprise_blocs= [child_element for child_element in entreprise_blocs if child_element.tag_name == 'div'and not child_element.tag_name == 'nav']
    print(len(entreprise_blocs))
    entreprises = [] 

    for div_element in entreprise_blocs:
        try:
            anchor_element = div_element.find_element(By.XPATH, './/a')
            
            entreprises.append(anchor_element.get_attribute('href'))
        except NoSuchElementException:
            print("No anchor element found in this div.")
    for entreprise in entreprises : 
        titre , addresse , secteur , Telephone , activities , informations_juridique,current_wilaya = get_data_entreprise(entreprise)
        informations_juridique =  ", ".join(informations_juridique)
        print(informations_juridique)
        ExtraVar = process_data_and_assign_variables(informations_juridique)    
        Nis =ons
        data = [titre, addresse, secteur, Telephone, activities,Effectif, Capital,Numéro_RC,juridique,Nis]

        workbook.save('donnees.xlsx')
        worksheet.append(data)

    print(current_wilaya[4])
    driver.get("https://www.pagesmaghreb.com/entreprises/{}?&page={}".format(current_wilaya[4],i))
    last_page =i
    with open('derniere_page.txt', 'w') as file:
        file.write(str(last_page))
    if i == number_of_pages :
        break
workbook.save('donnees.xlsx')

