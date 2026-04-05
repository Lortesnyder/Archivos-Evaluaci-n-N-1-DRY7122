import json
with open ("/home/devasc/labs/devnet-src/parsing/myfile.json", "r") as jsonfile:
    ourjson = json.load(jsonfile)
print(ourjson)
print(f"Access Token: {ourjson['access_token']}\nExpira en: {ourjson['expires_in']}")
print(f"Nuevo Token: {ourjson['refresh_token']}\nRefresca en: {ourjson['refreshtokenexpires_in']}")