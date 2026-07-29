import re
juridique = None
Effectif = None
Capital = None
Numéro_RC = None 
NIS= None
def make_valid_var_name(name):
    # Replace invalid characters with underscores
    return re.sub(r'\W|^(?=\d)', '_', name)
def is_var_not_extracted(var_name, extracted_vars):

    return var_name not in extracted_vars


def process_data_and_assign_variables(data_string):
    extracted_vars = []
    data_string = re.sub(r'RC\s*:\s*Numéro', 'Numéro_RC', data_string)
    # Find all key-value pairs in the string
    pairs = re.findall(r'(\w+)\s*:\s*([\w\sà]+)', data_string)
    
    # Create a dictionary from the pairs
    # values = {key: value.strip() for key, value in pairs}
    values = {make_valid_var_name(key): value.strip() for key, value in pairs}
    # Dynamically create variables
    for key, value in values.items():
        exec(f"{key} = '{value}'", globals())
        extracted_vars.append(key)
        # Print the variable and its value for confirmation
        print(f"{key} = {value}")
    
    return extracted_vars

# Example usage
data_string =" NIS ons :099905011134828, Date de début d'activité :01-01-1997, Forme juridique :SNC, Effectif :2 à 4, RC : Numéro :99B0222562, Capital :1500000"



extracted_vars = process_data_and_assign_variables(data_string)

# Output the extracted variable names
print("Extracted variables:", extracted_vars)

# Now you can access the variables directly
print(f"RC = {Numéro_RC}")
print(f"Effectif = {Effectif}")
print(f"Capital = {Capital}")
print(f"juridique = {juridique}")
