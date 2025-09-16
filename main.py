from BetterArc import *
from JsonVisualize import json_visualize

# json_formatting("tmp/personlabel.json", "tmp/[F]personlabel.json")
# exit()

# json_visualize("Output/personlabel.json")
driver=browser_init()
time.sleep(2)
simulate_get_list(driver)
time.sleep(3)
parser_network_respond(driver)
driver.quit()
