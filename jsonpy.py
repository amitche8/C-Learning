import json
import copy

# windows are IDed as well, ['lComponent']['idWtC']


def updateAssembly(case, componentName, newAssemblyName):
    caseIndex = int(case - 1)
    componentIndex = int(componentDict[componentName]) - 1
    assemblyID = float(assemblyDict[newAssemblyName])

    data['lVariant'][caseIndex]['building']['lComponent'][componentIndex]['idAssC'] = assemblyID

    print(f"Assembly updated for case {case}, component {componentName}, to {newAssemblyName}")

    pass


with open(r"C:\Users\amitc_crl\Desktop\wufijsonCase1.json", 'r') as f:
    data = json.load(f)

    assemblyDict = {}

    for assembly in data['lAssembly']:
        assemblyDict[assembly['n']] = assembly['id']
    
    componentDict = {}

    for component in data['lVariant'][0]['building']['lComponent']:
        componentDict[component['n']] = component['id']


    a = data['lVariant'][0]
    a['id'] = 13

    data['lVariant'].append(copy.deepcopy(a))

    a = data['lVariant'][0]
    a['id'] = 14

    data['lVariant'].append(copy.deepcopy(a))

    updateAssembly(2, "Floor", "_Slab_Whole Slab R20 (4)")
    updateAssembly(3, "Wall", "_Wall Wood R-13 FG Batt, 2x4, 16oc, OSB, R-4 EPS (5)")

    json_str = json.dumps(data, indent=4)
    with open(r"C:\Users\amitc_crl\Desktop\wufijsonCase2.json", "w") as f:
        f.write(json_str)

# print(json.dumps(data['lVariant'][0]['building']['lComponent'][0]['idAssC'], sort_keys=True, indent=2))
# print(json.dumps(data['lVariant'][0]['building']['lComponent'][0]['n'], sort_keys=True, indent=2))
