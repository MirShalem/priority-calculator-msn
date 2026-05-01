from playwright.sync_api import sync_playwright
import time
import urllib

item_id_list = """1102714
1072973
1122000
1122254
1022334
1082614
1012478
1032241
1352253
1004235
1052805
1152170
1382246
1113149
1132272
1190301""".split("\n")

    
def get_item_id(page, text):
    page.goto("https://msu.io/navigator/search?keyword=" + urllib.parse.quote(text, safe=''), wait_until="domcontentloaded")
    page.wait_for_selector("ul[class^=\"SearchResult_list\"] a[href]")
    href = page.locator("ul[class^=\"SearchResult_list\"] a[href]").get_attribute("href").split("/")[-1]
    return href
  
    
    
def fixit(page):  
    items = """Unchained Wand
Royal Von Leon Mage Cape
Royal Von Leon Mage Boots
Horntail Necklace
Mechanator Pendant
Neophyte Eye Accessory
Royal Von Leon Mage Hands
Dea Sidus Earring
Evolving White Gold Book <Epode>
Royal Von Leon Magician Helm
Royal Von Leon Mage Suit
Royal Black Metal Shoulder""".split("\n")
    for item in items:
        print(get_item_id(page, item))


def getting_cube_prices_by_item_id(page, item_id):
    page.goto("https://msu.io/navigator/item/" + str(item_id), wait_until="domcontentloaded")
    page.wait_for_selector("h1")
    return parse_cube_prices(page)
   
def get_info(page, item_id):
    page.goto("https://msu.io/maplestoryn/gamestatus/dynamicpricing/" + str(item_id), wait_until="domcontentloaded")
    sf_selector = "#b > table > tbody > tr > td:nth-child(2)"
    cubes_selector = "div[class*=_EnhancementCostSection_potentialTableContainer--table] tr td:nth-child(2)"
    page.wait_for_selector(sf_selector + ", " + cubes_selector)

    l = page.locator(sf_selector)
    starforceCosts = [((x.all_inner_texts())[0]) for x in l.all()]
    cubes = page.locator(cubes_selector).all()
    cube_prices = [x.all_inner_texts()[0] for x in cubes]
    return [starforceCosts, cube_prices]

    
def format_info(item_id, info):
    sfcosts, cubes = info
    sfcosts = sfcosts + ["-"] * (22 - len(sfcosts))
    cubes = cubes + ["-"] * (5 - len(cubes))
    return item_id + "\t" + "\t".join(sfcosts) + "\t" + "\t".join(cubes)
    
    
def get_all_info(page, items):
    result2 = ""
    for item_id in items:
        what = format_info(item_id, get_info(page, item_id))
        result2 += what
        result2 += "\n"
        print(what)
    return result2
 

result = ""
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    # result = get_all_info(page, item_id_list)
    result = get_all_info(page, ["1190301"])
    with open("output.txt", "w+") as f:
        f.write(result)
    
