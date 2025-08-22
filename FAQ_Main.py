#This is intended to be the main code script for ArmorWall Plus FAQs. 
#This will focus on most popular questions for ArmorWall and their answers, either via documentation, online link or direct answers. 
#Enter keywords when asked by the prompt and follow the steps. 
#Most popular documents: ArmorWall Install Guide, LiquidArmor FJ, Fastener Guide, Concealor Fastener Catalog, DuraGard WD Detail, ArmorWall Plus Product Information Sheet, NFPA 285, ASTM E119, ArmorDry
#Most Popular subjects: Weatherization (liquid and tape), fastener pull-out and pull-through values, fastener safety factors

#Let's start with most popular documents:
from colorama import Fore, Style, init
init(autoreset=True)
import webbrowser

#while True:
def user_input():
        keyword = input('Enter a keyword: ').lower()
        if "EPD" in keyword or "environment" in keyword:
                webbrowser.open_new_tab(r'https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/armorwall-plus-environmental-product-declaration.pdf')
                webbrowser.open_new_tab(r'C:\Users\td1679\OneDrive - DuPont\Documents\1l. Safety Data Sheets\EPD\ArmorWall EPD.pdf')
        if "armorwall" in keyword or "install" in keyword:
                webbrowser.open_new_tab(r'https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/DuPont-ArmorWall-Plus-Installation-Manual.pdf ')
                webbrowser.open_new_tab(r'https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/armorwall-plus.pdf ')
                print(Fore.LIGHTCYAN_EX + 'Opening the link to the ArmorWall Plus Install Guide...')
                print(Fore.LIGHTCYAN_EX + 'Opening the link to the ArmorWall Plus Product Information Sheet...' )
                print(Fore.GREEN + 'Operation completed.')
                #break
        elif  "tape" in keyword or "duragard" in keyword:
                print('DuraGard WD does not have a public link; so, it will now open via Adobe Acrobat...  ')
                
                webbrowser.open_new_tab(r'C:\Users\td1679\OneDrive - DuPont\Documents\1a. Install Guides\ArmorWall\Adhesives\DuraGard™ WD Installation One Pager.pdf')  
                webbrowser.open_new_tab(r"C:\Users\td1679\OneDrive - DuPont\Documents\1aa. ArmorWall Product Information Sheets\a- Adhesives\2- DuraGard WD\DuPont™ DuraGard™ WD_PIS.pdf")
                print('For base of wall transitions to CMU, DuraGard CM, Henry BlueSkin SA, Henry BlueSkin TWF and 3M 3015 TWF are all viable options. DuraGard CM is regarded as the most unpopular due to wet setting liquid sealant requirement at every tape overlap.')
                print(Fore.GREEN + 'Operation completed.')
                #break
        elif "fastener" in keyword or "concealor" in keyword or "dewalt" in keyword:
                print('Here is the link to the Fastener Install Guide:' + Fore.LIGHTCYAN_EX + ' https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/dupont-armorwall-systems-fastener-guide.pdf')
                webbrowser.open_new_tab(r'https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/dupont-armorwall-systems-fastener-guide.pdf')
                print('Cladding fastener pull out value (fastener withdrawal capacity) from ArmorWall Plus substrate is 284 lbs and can be found at page 3 of the ArmorWall PLus Product Information Sheet.')
                webbrowser.open_new_tab(r'https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/armorwall-plus.pdf')
                print('Opening concealor fastener catalog pdf...')
                webbrowser.open_new_tab(r'C:\Users\td1679\OneDrive - DuPont\Documents\1aa. ArmorWall Product Information Sheets\b- Fasteners\Cladding Screws\CONCEALOR_CATALOG.pdf')
                print('Opening DeWalt Aggregator webpage...')
                webbrowser.open_new_tab(r'https://anchors.dewalt.com/anchors/products/mechanical-anchors/screw-anchors/aggre-gator/aggre-gator_hex_washer_head.php')
                print('For cladding fasteners longer than 2 1/2", opening dagger fasteners:')
                webbrowser.open_new_tab(r'https://www.daggerz.com/prod-31-1-39-38/dagger-deck-screws-star-flat-w-nibs-t17-tan-acq-dagger-ultra-guard-coating.html')
                print('Opening approved cladding fastener spreadsheet.')
                webbrowser.open_new_tab(r'C:\Users\td1679\OneDrive - DuPont\Documents\1b. ArmorWall Testing Results-Reports\Fasteners\Cladding Screws\AW Fastener Evaulation Protocol (tested fasteners).xlsx')
                print(Fore.GREEN + 'Operation completed.')

                #break
        elif "sealant" in keyword or "liquidarmor" in keyword:
                print('Here is the link to the LiquidArmor FJ installation procedure:' + Fore.LIGHTCYAN_EX + ' https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/DuPont-LiquidArmorFJ-Installation-Manual.pdf')   
                print('Here is the LiquidArmor FJ Product Information Sheet Online link:' + Fore.LIGHTCYAN_EX + ' https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/liquidarmor-fj.pdf')
                print('Additonally opening the newer pdf version...')
                webbrowser.open_new_tab(r'C:\Users\td1679\OneDrive - DuPont\Documents\1aa. ArmorWall Product Information Sheets\a- Adhesives\1- LiquidArmor FJ\DuPont™ LiquidArmor™ FJ_PIS.pdf')
                print(Fore.GREEN + 'Operation completed.')
                #break
                #print('Here is the link to the LiquidArmor FJ installation procedure:' + Fore.LIGHTCYAN_EX + ' https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/DuPont-LiquidArmorFJ-Installation-Manual.pdf')
        elif "fire" in keyword or "nfpa" in keyword or "astme119" in keyword:
                print(Fore.LIGHTCYAN_EX + 'Opening ArmorWall Plus ESL-1442(NFPA 285) listing...')
                print(Fore.LIGHTCYAN_EX + 'Opening ArmorWall Plus ESL-1302(ASTM E119) listing...')
                webbrowser.open_new_tab(r'https://icc-es.org/report-listing/esl-1302/')
                webbrowser.open_new_tab(r'https://icc-es.org/report-listing/esl-1442/')
                print('Allowable spray foams in stud cavity are Hunstman Pro and BSAF. Both are closed cell foam plastic.')
                print('We have no approvals with open cell foams in stud cavity.')
                print(Fore.GREEN + 'Operation completed.')
                #break
        elif "stucco" in keyword or "armordry" in keyword or "drainage" in keyword:
                print(Fore.LIGHTCYAN_EX+ 'There are no live versions yet, opening ArmorDry PIS and Technical bulletin documentation via Adobe Acrobat...')
                webbrowser.open_new_tab(r"C:\Users\td1679\OneDrive - DuPont\Documents\1aa. ArmorWall Product Information Sheets\a- Adhesives\4- ArmorDry Drainage Mat\PIS\DuPont(TM)-ArmorDry(TM)-Exterior Drainage Mat- Pre-Commercial PIS- April 2025.pdf")
                webbrowser.open_new_tab(r"C:\Users\td1679\OneDrive - DuPont\Documents\1aa. ArmorWall Product Information Sheets\a- Adhesives\4- ArmorDry Drainage Mat\Technical Piece\SC01559-ArmorWall Stucco-Tech Bulletin-Digital.pdf")
                print('ArmorDry cost will be priced at $0.25/ft2 for stucco-type applications and $0.95/ft2 more for Rainscreen applications.')
                print(Fore.GREEN + 'Operation completed.')
                #breaks
        elif "structural" in keyword or "cladding" in keyword:
                print('Opening Cladding Attachment Table, ESL 1543, public version...')
                webbrowser.open_new_tab(r'https://icc-es.org/report-listing/esl-1543/')
                
                webbrowser.open_new_tab(r'https://www.dupont.com/content/dam/dupont/amer/us/en/performance-building-solutions/public/documents/en/armorwall-icc-es-listing-report-esl-1536.pdf')
                print('Opening Panel Deflection listing, ESL-1306...')
                webbrowser.open_new_tab(r'https://icc-es.org/report-listing/esl-1306/')
                print('Opening Fastener Pull Through Study, ASTM D1761... Warning! This document is private!')
                webbrowser.open_new_tab(r'C:\Users\td1679\OneDrive - DuPont\Documents\1b. ArmorWall Testing Results-Reports\Structural\Fastener Performance\Fastener Pull-Through Withdrawal Study 7-8-21.pdf')
                print('Opening Panel Shear Performance listing, ESL-1536...')
                print(Fore.GREEN + 'Operation completed.')
                #break
        elif "repair" in keyword:
                print("Sealant repair method: \n 1) Abrade the cured joint flashing enough to remove the outer surface using a wire brush, sandpaper, or similar. \n 2) Clean the abraded surface using acetone, ensuring that all loose material is removed. Allow solvent to dry completely. \n 3) Recoat with a minimum 30 wet mils of joint flashing.")
        elif "warranty" in keyword:
                print('Here is the information on how sales can request a warranty form for their project via ArmorWall Entitlement in Salesforce. Once that is completed, Brenda Noble will generate the warranty document. ')
                webbrowser.open_new(r'C:\Users\td1679\OneDrive - DuPont\Documents\1c. ArmorWall Sales\Warranty Form')
        elif "salesforce" in keyword or "opportunity" in keyword:
                print('Here is the SalesForce link for all project opportunities and/or won projects:')
                webbrowser.open_new(r'https://ps-crm-dupont.lightning.force.com/lightning/r/Folder/00l3f000000tPDNAA2/view?queryScope=userFolders')
                print('Additionally, the DashBoard Holly Hartling has provided:')
                webbrowser.open_new(r'https://ps-crm-dupont.lightning.force.com/lightning/r/Dashboard/01Z5x0000013bPcEAI/view?queryScope=userFolders')
                print('Here are Won AW Opportunities for 3Q25 in SalesForce:')
                webbrowser.open_new(r'https://ps-crm-dupont.lightning.force.com/lightning/r/Report/00OUz00000D57KjMAJ/view')
        else:
                print(Fore.RED + 'No keyword match was found. Please try entering a different keyword.')
        #break
        #remove this break after your code is complete so that the code keeps asking keyword until user has entered something that matches the one in the database
        