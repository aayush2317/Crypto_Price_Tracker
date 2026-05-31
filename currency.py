import requests
url="https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,dogecoin,ethereum,solana,cardano,tether&vs_currencies=inr"
response=requests.get(url)
data=response.json()
price=data["bitcoin"]["inr"]
print(f"Bitcoin price = {price} Rs")
price1=data["dogecoin"]["inr"]
print(f"Dogecoin price = {price1} Rs")
price2=data["ethereum"]["inr"]
print(f"Ethereum price = {price2} Rs")
price3=data["solana"]["inr"]
print(f"solana price = {price3} Rs")
price4=data["cardano"]["inr"]
print(f"Cardano price = {price4} Rs")
price5=data["tether"]["inr"]
print(f"Tether price = {price5} Rs")