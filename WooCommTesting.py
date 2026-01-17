from woocommerce import API

#print("Hello World")
#x = 5
#print(x)

wcapi = API(

)

r = wcapi.get("products")
print("Status code: ", r.status_code)

#prints the entirety of the top product (can see all info in json form)
#print("Testing to get product names", wcapi.get("products", params={"per_page": 1}).json()[0])

products = wcapi.get("products", params={"per_page": 5}).json()
#per_page is effectively the i iterator

for item in products:
    tags = None
    animals = None
    categories = None
    tagsFlag = False
    animalsFlag = False
    categoriesFlag = False

    attributes = item.get("attributes") #get attributes
    for attribute in attributes:
        if(tagsFlag == False):
            if("PythonTags" in attribute.values()):
                tags = attribute.get("options", "(no tags)")
                tagsFlag = True
            else:
                tags = None

        if(animalsFlag == False):
            if("Animals" in attribute.values()):
                animals = attribute.get("options", "(no tags)")
                animalsFlag = True
            else:
                animals = None

        if(categoriesFlag == False):
            if("Animals" in attribute.values()):
                categories = attribute.get("options", "(no tags)")
                categoriesFlag = True
            else:
                categoriesFlag = None


    print(
        item.get("name", "(no surname"), ", ",
        item.get("id", "(no firstname)"), ", ",
        item.get("price", "(no id"), 
        ", tags:", tags, 
        ", animal tags: ", animals,
        ", categories: ", categories
    )

    #if attributes:
    #    for attribute in attributes:
    #        print(attribute)


    # testing basic remote updating of product data
#data = {"regular_price": "7.00"}
#wcapi.put("products/947", data)
#print("New price for product is", data["regular_price"])


#custom data to fill products with
#possible_tags have everything that'll be in these, bc its mimicking whatll be taken in from Lightspeed
possible_categories = ["oil", "bracelet", "crystal"]
possible_animals = ["frog"]


        