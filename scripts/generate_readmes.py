#!/usr/bin/env python3
"""Generate every README.md in the repo from the DATA table below.

To add a print:
  1. Put the file in its <Category>/<Subcategory>/ folder (multi-file designs get
     their own subfolder).
  2. Add a row to that subcategory in DATA:
        (files, preview image stem, source, notes)
     - files: paths relative to the subcategory; a folder ends with "/"
     - source: a URL, OWN (my design), PERPLEXING (Gridfinity generator) or
       MISSING (unknown, shown as "Missing")
     A new subcategory is just a new key; a new category also needs adding to ORDER.
  3. Run:  python3 scripts/generate_previews.py && python3 scripts/generate_readmes.py

The READMEs are overwritten, so edit DATA here, not the README files. The script
reports files that have no row, rows whose files or preview images are missing,
and loose model files left in the repo root.
"""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
MW = "https://makerworld.com/en/models/"
PR = "https://www.printables.com/model/"
TV = "https://www.thingiverse.com/thing:"
OWN = "OWN"
MISSING = None
PERPLEXING = "https://gridfinity.perplexinglabs.com/"

# Each row: (files, image stem, source url | OWN | None, notes)
#   files: list of paths relative to the subcategory folder (a folder path ends with '/')
DATA = {
 "3D-Printer": {
  "_desc": "Accessories, upgrades and tools for the printers themselves.",
  "Bambu-P1S": [
   (["A1 Poop Bucket.3mf"], "A1 Poop Bucket", MW + "760056-optimized-a1-and-mini-universal-poop-bin-lightweig", ""),
   (["Bambu_P1S_AMS_Flipper_V1.4_for_ABS.3mf"], "Bambu_P1S_AMS_Flipper_V1.4_for_ABS", MW + "1363398-ams-flipper-better-access-to-your-p1s-x1c-p2s", ""),
   (["Calipers Holder.3mf"], "Calipers Holder", MW + "217585-calipers-holder-x1-p1-side-storage-series", ""),
   (["Hang on side tool holder.3mf", "Hang on side tool holder HEX.3mf"], "Hang on side tool holder", MW + "786111-x1c-and-p1s-p1p-hang-on-side-tool-holder-v2", ""),
   (["Hook.3mf"], "Hook", MW + "1489048-hook-for-p1s-cloth-scrapper-etc", ""),
   (["LiquidGlueHolder.3mf"], "LiquidGlueHolder", MW + "698290-x1c-p1s-glue-holder", ""),
   (["P1S Poop Shoot.3mf"], "P1S Poop Shoot", MW + "714868-eco-filament-poop-bin-x1-x1c-p1p-and-p1s", ""),
   (["P1S Riser - Full Print.3mf", "P1S Riser - Anti Vibration Feet.3mf"], "P1S Riser - Full Print", MW + "1347731-x1-p2s-p1s-poop-chute-under-printer-storage#profileId-1389787", "Anti-vibration feet profile: [link](" + MW + "1347731-x1-p2s-p1s-poop-chute-under-printer-storage#profileId-2576632)"),
   (["Scraper Grip by Bambu Lab-colored.3mf"], "Scraper Grip by Bambu Lab-colored", MW + "12702-bambu-scraper-grip", ""),
   (["ScraperHolder_v2.3mf"], "ScraperHolder_v2", MW + "663681-x1c-p1s-bambu-scraper-grid-side-holder", ""),
   (["SideBox.3mf"], "SideBox", MW + "661728-x1c-p1s-side-storage-container", ""),
   (["Side_spool_holder_for_AMS_Flipper_PLA.3mf"], "Side_spool_holder_for_AMS_Flipper_PLA", MW + "1381074", "Side spool mount for the AMS Flipper. Link found by search, please verify"),
   (["P1S-BS_ExtSpoolExtender_v2.3mf"], "P1S-BS_ExtSpoolExtender_v2", MISSING, "\"P1S External Spool Extender for AMS Flipper\" by gchrix"),
   (["a1_mini_anti-vibration_pad.3mf"], "a1_mini_anti-vibration_pad", MW + "971902", "TPU anti-vibration feet for the A1 / A1 Mini"),
   (["TowelHook/"], "Combined-Hook", MW + "1502830-gravity-towel-hook-set", "`OriginalHook.3mf` is the original. `Combined-Hook` is my remix using the P1S clip from `Hook.3mf`."),
  ],
  "Filament": [
   (["Spool Shelf 1inch print profile.3mf"], "Spool Shelf 1inch print profile", MW + "88779-filament-spool-shelf-honeycomb", ""),
   (["Spool-Honeycomb.3mf"], "Spool-Honeycomb", MW + "100319-bambu-lab-reusable-spool-holder#profileId-107033", "Reusable spool"),
   (["PROF3D+-+Gyroid+Spool.3mf"], "PROF3D+-+Gyroid+Spool", MW + "108134-gyroid-pattern-reusable-spool-bambu-lab-refill-com#profileId-115479", "Reusable spool"),
   (["Spool-A1-Mini.3mf"], "Spool-A1-Mini", MW + "237007-bambu-lab-a1-mini-reusable-spool-ams-lite#profileId-253062", "Reusable spool"),
   (["Filament clip+Remover.3mf"], "Filament clip+Remover", MW + "521654-filament-clip-for-bambu-spools#profileId-438208", ""),
   (["Generic-FilamentClip-MultipleSizes.3mf"], "Generic-FilamentClip-MultipleSizes", MW + "925481-perfect-filament-clip", ""),
   (["Measure Stick Filament 1kg.3mf"], "Measure Stick Filament 1kg", MW + "1595813", "Link found by search, please verify"),
   (["Pinless_RFID_tag_swatches.3mf"], "Pinless_RFID_tag_swatches", MISSING, "\"BambuLab RFID Storage Box\" by Barmen"),
   (["SilicagelBox.3mf"], "SilicagelBox", MW + "766427-large-silica-box#profileId-701732", ""),
   (["All in One Desiccant box set for AMS.3mf"], "All in One Desiccant box set for AMS", MW + "667737-ams-drypods#profileId-595332", ""),
   (["Plugin Drybox clip.3mf"], "Plugin Drybox clip", MW + "766276-prusa-mini-power-brick-under-desk-mounting-clips#profileId-701596", ""),
   (["Magnetic Dehumidifier Mount V1.3mf"], "Magnetic Dehumidifier Mount V1", PR + "851523-magnetic-mount-for-hornady-rechargeable-dehumidifi", ""),
   (["Sunlu+Button+Button+Cover.3mf"], "Sunlu+Button+Button+Cover", MW + "2166538-sunlu-ams-heater-anti-bump-cover#profileId-2349318", "Sunlu AMS heater"),
   (["SUNLU+DRYER+LATCH+V5.3mf"], "SUNLU+DRYER+LATCH+V5", MW + "2219241-latch-for-sunlu-ams-dryer#profileId-2413310", "Sunlu AMS heater"),
   (["Sunlu-Handle.3mf"], "Sunlu-Handle", MW + "1897600-sunlu-ams-heater-handle#profileId-2033240", "Sunlu AMS heater"),
  ],
  "Printing-Tools": [
   (["SupersetterV1Published.3mf"], "SupersetterV1Published", MW + "1306631", "Printable threaded-insert press"),
   (["HexKeyHandles-SingleColor.3mf", "HexKeyHandles-MultiColor.3mf"], "HexKeyHandles-MultiColor", MW + "2114844", "Handles for the Bambu Lab hex keys"),
   (["Magnet-Insertion-Rig/"], "rebuilt-magnet-insertion-rig-base", PR + "1504241-magnet-insertion-jig-for-gridfinity-rebuilt", "For pressing magnets into Gridfinity Rebuilt bins (linked from the Perplexing Labs generator)"),
   (["Mallet.3mf"], "Mallet", MISSING, ""),
   (["Lithophane-Template.3mf"], "Lithophane-Template", OWN, "Template project for printing lithophanes"),
  ],
 },
 "Home": {
  "_desc": "Things for around the house.",
  "Kitchen": [
   (["Banana Hanger.3mf"], "Banana Hanger", MW + "92073-banana-hanger#profileId-98465", ""),
   (["DishwasherSlider-10X2mm.3mf"], "DishwasherSlider-10X2mm", MW + "1638212-dishwasher-clean-dirty-slider", ""),
   (["DogBreadClip.3mf"], "DogBreadClip", MW + "391545-dog-bread-clip#profileId-292570", ""),
   (["Magnetic Cup Holder.3mf"], "Magnetic Cup Holder", MW + "868591-magnetic-cup-holder", ""),
   (["sponge_holder.3mf"], "sponge_holder", MW + "1546096-kitchen-sponge-holder#profileId-1623457", ""),
   (["Spice-Shelf.gcode.3mf"], "Spice-Shelf.gcode", MISSING, "\"Gewürzablage\" (spice shelf) by ShillyShorty. Pre-sliced"),
   (["Animal_Cracker_Bear_Cap_V1.3mf"], "Animal_Cracker_Bear_Cap_V1", MISSING, "\"Animal Cracker Bear Cap\" by dryfiredude"),
   (["Vortex Fruit Washer L W Support Easy.3mf", "Vortex Fruit Washer Cap.3mf"], "Vortex Fruit Washer L W Support Easy", MW + "1575906-vortex-fruit-washer-size-l#profileId-1696540", "Cap profile: [link](" + MW + "1575906-vortex-fruit-washer-size-l#profileId-1701789)"),
  ],
  "Bathroom": [
   (["ToothPasteSqueezer.3mf"], "ToothPasteSqueezer", MW + "1179076-tube-roller-squeezer#profileId-1188924", ""),
   (["ToothPasteSqueezer-2.3mf"], "ToothPasteSqueezer-2", MW + "86857-improved-ratchet-toothpaste-tube-squeezer#profileId-121353", ""),
   (["Manscaped head shaver.3mf"], "Manscaped head shaver", MW + "2269306", "Holder for the Dome Shaver Plus in the shower"),
   (["Trimmer stand.3mf"], "Trimmer stand", MW + "1549790", "Manscaped Lawnmower 3.0 stand"),
   (["manscaped_lawnmower5_stand.3mf"], "manscaped_lawnmower5_stand", MISSING, "\"Manscaped Lawnmower 5.0 Stand (with attachments)\" by PSV Design"),
  ],
  "Soaps": [
   (["Bluey.3mf"], "Bluey", MW + "233280-bluey-no-supports-needed#profileId-249984", ""),
   (["TimePlast-Soap-Template.3mf"], "TimePlast-Soap-Template", OWN, "Template project with settings for TimePlast soap filament. Start new soap models from this."),
  ],
  "Household": [
   (["Mario Tissue Box Kroger.3mf"], "Mario Tissue Box Kroger", MW + "1098036-kleenex-tissue-box-mario", ""),
   (["GravityWallHanger.3mf"], "GravityWallHanger", MW + "1165186-gravity-wall-hanger-print-in-place", ""),
   (["Hanger_Strong.3mf"], "Hanger_Strong", MW + "22400-shower-hanger", ""),
   (["The_Brush_Washer_full.3mf"], "The_Brush_Washer_full", MW + "1623016", "Paint brush washer. A V2 is at [model 2927579](" + MW + "2927579)"),
   (["O-Rings/"], "top_20_orings", MW + "566591", "`top_20_orings.3mf` is the 20 most common sizes. `oring-generator.3mf` source unknown"),
   (["ButtonTurnLatch.3mf", "HalfButtonTurnLatch.3mf"], "ButtonTurnLatch", PR + "90529-button-turn-latch", ""),
   (["Wifi-QR-Stand/"], "wifi_stand_up", MW + "1898117-wifi-qrcode-stand-up", "QR codes made with the [QR generator](https://makerworld.com/en/makerlab/parametricModelMaker?designId=476280&from=model_page&modelName=qrcode.scad&protected=true&unikey=6d44659d-d79c-4faa-8fa3-685742635dba)"),
   (["ChargingStationSeparator/"], "separator", OWN, "OpenSCAD source and generator script included"),
   (["DoorBellSidingWedge/"], "wedge", OWN, "OpenSCAD source and generator script included"),
  ],
 },
 "Organization": {
  "_desc": "Storage and organizing: Gridfinity, batteries, desk and general bins.",
  "Gridfinity": [
   (["BookfinityConsumables-3x4-4U.3mf"], "BookfinityConsumables-3x4-4U", MW + "1978845-bookfinity-complete-collection#profileId-2128526", ""),
   (["Bookfinity-GluePen-5x3-10U.3mf"], "Bookfinity-GluePen-5x3-10U", MW + "2293234-bookfinity-storage-for-bosch-gluepen", ""),
   (["Bookfinity-GluePen-Bins.3mf"], "Bookfinity-GluePen-Bins", PERPLEXING, "Made with the Perplexing Labs generator and ToolTrace.ai"),
   (["CableOrganizer-Dual-6U.3mf"], "CableOrganizer-Dual-6U", MW + "2069497-gridfinity-cable-organizer#profileId-2235050", ""),
   (["CableOrganizer-Wide-6U-11U.3mf"], "CableOrganizer-Wide-6U-11U", MW + "2069497-gridfinity-cable-organizer#profileId-2533872", ""),
   (["Xacto_and_Blades.3mf"], "Xacto_and_Blades", MW + "1184195-gridfinity-for-xacto-knife-and-extra-blades#profileId-1194921", "Modified"),
   (["Proxmark_3_Easy_Gridfinity_Container_-_PLA.3mf"], "Proxmark_3_Easy_Gridfinity_Container_-_PLA", MW + "1061756-gridfinity-tray-for-proxmark-3-easy#profileId-1050111", ""),
   (["Book_of_Stamps_Holder.3mf"], "Book_of_Stamps_Holder", MW + "887499-gridfinity-book-of-stamps-holder#profileId-843092", "Modified"),
   (["Gift_card_organizer.3mf"], "Gift_card_organizer", MW + "2374495-gift-card-alphabetical-organizer#profileId-2599286", ""),
   (["Gridfinity-spice-drawer.3mf"], "Gridfinity-spice-drawer", MW + "1592045", ""),
   (["Spice_Rack_-_4_Block_Depth.3mf", "Spice_Rack_-_3_Block_30mm_Depth_Sliced_2Color.gcode.3mf"], "Spice_Rack_-_4_Block_Depth", MW + "2784283", "Modular drawer spice rack, 4- and 3-block deep"),
   (["Gridfinity_BandAid.3mf"], "Gridfinity_BandAid", MW + "1235574", "\"Gridfinity Band Aid\" by captainhagbard. Link found by search, please verify"),
   (["Gridfinity_Tape_Holder.3mf"], "Gridfinity_Tape_Holder", MISSING, "\"Gridfinity Tape Holder\" by C7 Modeling"),
   (["4x3x40mm_Gridfinity_Cheque_Holder.3mf"], "4x3x40mm_Gridfinity_Cheque_Holder", MISSING, "\"4x3x40mm Gridfinity Cheque Holder\" by pmorgan"),
   (["Hole_Punch_Gridfinity_Bin.3mf"], "Hole_Punch_Gridfinity_Bin", MW + "2263437", "Fiskars-style handheld punches"),
   (["Swingline_1_Hole_Punch_Gridfinity.3mf"], "Swingline_1_Hole_Punch_Gridfinity", MISSING, "\"Swingline Low Force 1 Hole Punch 74017 Gridfinity\" by Maw-Maw's Treats"),
   (["4x_Hot_end_1.3.3mf"], "4x_Hot_end_1.3", MW + "755774-gridfinity-hotend-holder-bambu-x1-p1-no-ams-needed#profileId-689914", ""),
   (["Gridfinity_CR12xx_Coin_Battery_Storage.3mf"], "Gridfinity_CR12xx_Coin_Battery_Storage", MW + "1516518-cr12xx-coin-battery-storage-for-gridfinity", ""),
   (["Gridfinity_CR16xx_Coin_Battery_Storage.3mf"], "Gridfinity_CR16xx_Coin_Battery_Storage", MW + "1537291-cr16xx-coin-battery-storage-for-gridfinity", ""),
   (["Gridfinity_CR20xx_Coin_Battery_Storage.3mf"], "Gridfinity_CR20xx_Coin_Battery_Storage", MW + "1381659-cr20xx-coin-battery-storage-for-gridfinity", ""),
   (["Gridfinity_CR24xx_Coin_Battery_Storage.3mf"], "Gridfinity_CR24xx_Coin_Battery_Storage", MW + "1457723-cr24xx-coin-battery-storage-for-gridfinity", ""),
   (["1025+Coin+Battery.3mf"], "1025+Coin+Battery", MW + "1664435-cr1025-coin-battery-storage-for-gridfinity", ""),
   (["Gridfinity_LR4x_Coin_Battery_Storage.3mf"], "Gridfinity_LR4x_Coin_Battery_Storage", MW + "1556965-lr44-sr44-battery-storage-for-gridfinity", ""),
   (["magnet-holders.3mf"], "magnet-holders", MW + "547096", "Remix by mkstowe of [model 200704](" + MW + "200704). Link found by search, please verify"),
   (["Checkbook.3mf"], "Checkbook", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["HolePunch.3mf"], "HolePunch", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["JunkDrawer-BasePlates.3mf", "junk-drawer-base.3mf", "JunkDrawer-BigBin.3mf"], "JunkDrawer-BasePlates", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["MasterBathroomDrawer-BasePlates.3mf"], "MasterBathroomDrawer-BasePlates", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["OfficeDrawer-BasePlates.3mf", "OfficeDrawer-Bins.3mf"], "OfficeDrawer-BasePlates", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["WorkBenchDrawer-BasePlates-Bins.3mf"], "WorkBenchDrawer-BasePlates-Bins", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["gf-rebuilt-bin-4x2x6-s1x1-Solid-9e5b5.stl"], "gf-rebuilt-bin-4x2x6-s1x1-Solid-9e5b5", PERPLEXING, "Made with the Perplexing Labs generator"),
   (["Extruder/"], "extruder", OWN, "OpenSCAD source included"),
  ],
  "Batteries": [
   (["Battery.3mf"], "Battery", MW + "798846-battery-holder-aa-aaa-easy-support-ver2-0", ""),
   (["Battery+Storage+Box.3mf"], "Battery+Storage+Box", MW + "1628053-battery-storage-box-aa-and-aaa-batteries#profileId-1719122", ""),
   (["BatteryTray.3mf"], "BatteryTray", MW + "523109-wall-mounted-shelf#profileId-1192538", ""),
   (["CoinBattery/"], "CR2032-C", OWN, "OpenSCAD source included. STLs for CR1632, CR2025, CR2032, CR2450 and LR44"),
  ],
  "Desk-Office": [
   (["Desk Paper Organizer - Landscape.3mf"], "Desk Paper Organizer - Landscape", MW + "1647352-desk-paper-organizer#profileId-2556927", ""),
   (["BOOK_COVER_HIDDEN-STORAGE.3mf"], "BOOK_COVER_HIDDEN-STORAGE", MW + "1346739-book-with-hidden-storage-print-in-place", ""),
   (["YesBes-Wire-Runway-Corner.3mf"], "YesBes-Wire-Runway-Corner", MW + "1155700", "90° corner for 15x15 mm YesBes wire runway. Link found by search, please verify"),
  ],
  "General-Storage": [
   (["StorageBin.3mf"], "StorageBin", MW + "688468-easy-removable-poop-bucket-a1-a1-mini", ""),
   (["Bandaid+Organizer.3mf"], "Bandaid+Organizer", MW + "1199410", "Bandaid organizer / first aid kit"),
   (["Capsule-Box.3mf", "Capsule-Box-SlidingLid.3mf", "Capsule-Box-HingedLid.3mf"], "Capsule-Box", MW + "1917697", "Box with a choice of sliding or hinged lid"),
   (["MedicationVialStorage/"], "Vial", PR + "663390-vial-holder-for-medication-peptides", ""),
  ],
 },
 "Tech": {
  "_desc": "Phones, smart home and computer hardware.",
  "Phone": [
   (["iPhone15Max-MiddleFinger.3mf"], "iPhone15Max-MiddleFinger", MW + "863022-iphone-15-pro-max-case-sliding-middle-finger#profileId-813642", ""),
   (["iPhone15Max-TPUCase.3mf"], "iPhone15Max-TPUCase", PR + "594161-iphone-15-pro-max-tpu-case-with-magsafe/files", ""),
   (["IPHONE case 14 to 16.3mf"], "IPHONE case 14 to 16", MISSING, "\"IPhone 14-15-16 Case\" by AEKI"),
   (["MagsafeStand.stl"], "MagsafeStand", MW + "824914-iphone-magsafe-charger-stand-dock", ""),
   (["MagSafe charger pad.3mf"], "MagSafe charger pad", MW + "1628750-renault-5-e-tech-magsafe-charger-enhancement#profileId-1719919", ""),
   (["USBPlug.stl"], "USBPlug", MW + "432846-usb-c-cover#profileId-337446", ""),
  ],
  "Smart-Home": [
   (["ESP32-Cam-Stand.3mf"], "ESP32-Cam-Stand", MW + "859649-esp32-cam-case-with-stand-remix#profileId-809601", ""),
   (["ESP32-Case-External-Antenna-WLED-HexHead.3mf"], "ESP32-Case-External-Antenna-WLED-HexHead", MW + "403406-wled-esp8266-12f-nodemcu-v3-case-esp-8266", ""),
   (["apple_tv_1080p_mount_v1.3mf"], "apple_tv_1080p_mount_v1", MISSING, "\"Apple TV HD (Apple TV 4th generation) - Wall Mount\" by kapsaicin"),
   (["WLED-Box/"], "box", OWN, "Blender and OpenSCAD sources included"),
   (["BluetoothProxyCase/"], "BlueToothProxyCase", OWN, ""),
  ],
  "Computer": [
   (["OpenRack-2U/"], "OpenRack_2U_Base_19inch", MW + "1054148", "19\" base and inserts. See also the [OpenRack collection](https://makerworld.com/en/collections/4688160-openrack-collection)"),
   (["JetsonOrinNano-A603-Case/"], "JetsonOrinNano-A603-Case", OWN, "OpenSCAD source included"),
   (["M2-Extender/"], "M.2.rej", MISSING, ""),
   (["MSi_GTX_1050_Ti_LP_Low_Profile_IO_Bracket_1.3mf"], "MSi_GTX_1050_Ti_LP_Low_Profile_IO_Bracket_1", MISSING, "Low-profile IO bracket for MSI GTX 1050 Ti 4GT LP by Nexaner, a remix of [Thingiverse 5423512](" + TV + "5423512)"),
   (["Rackfinity-2U-Closed.3mf"], "Rackfinity-2U-Closed", MW + "2420842-rackfinity-2u", "Closed panel profile"),
   (["Ethernet-Cable-Splitter.3mf"], "Ethernet-Cable-Splitter", MW + "870657", "Separates twisted pairs when terminating cable. Link found by search, please verify"),
   (["Wireless-Mouse/"], "Wireless+Mouse+Top+Shell", MW + "13716-wireless-mouse-002", "Assembly guide PDF included"),
  ],
 },
 "Kids": {
  "_desc": "Toys, fidgets, wall art and fun stuff for kids.",
  "Fidgets-Flexi": [
   (["Three color Gear Fidget.3mf"], "Three color Gear Fidget", MW + "1675873-gear-fidget-spinner-print-in-place#profileId-1774836", ""),
   (["CoffeeCupFidget.3mf"], "CoffeeCupFidget", MW + "2575283-prank-fidget-coffee-cup#profileId-2839697", ""),
   (["Flexi Shark.3mf"], "Flexi Shark", MW + "1170213-articulated-shark#profileId-1178336", ""),
   (["Snake_with_Scales_v1_project.3mf"], "Snake_with_Scales_v1_project", MW + "237824-articulated-snake-with-scales#profileId-659843", ""),
   (["Mini-Dolphin-Multicolor.3mf", "Mini-Dolphin-SingleColor.3mf"], "Mini-Dolphin-Multicolor", MW + "1686035-tiny-dolphin-articulated-keychain#profileId-1786586", ""),
   (["Dumpling_clicker_v2.3mf"], "Dumpling_clicker_v2", MW + "2764007-dumpling-clicker", ""),
   (["BUTTER+CLICKER+KEYCHAIN+3MF.3mf"], "BUTTER+CLICKER+KEYCHAIN+3MF", MISSING, "\"Viral Butter Clicker Keychain\" by TOXIC PEACH"),
   (["Star_dancer_fidget_twist.3mf"], "Star_dancer_fidget_twist", MW + "2208902-star-dancer-fidget-twist", ""),
   (["Star_dancer_V3.3mf"], "Star_dancer_V3", MISSING, "\"Star Dancer Fidget V3\" by Swampy3d, a remix of the fidget twist above"),
   (["Longarmsbotharms.3mf"], "Longarmsbotharms", TV + "7087314", ""),
  ],
  "Toys-Props": [
   (["Banana_blade YY version.3mf"], "Banana_blade YY version", MW + "1414821-nanakatana-the-banana-sword-katana-blade", ""),
   (["Nanakatana_V2_update_gear_size.3mf"], "Nanakatana_V2_update_gear_size", MW + "1944497-nanakatana-v2-twist-to-open-banana-katana#profileId-2160934", ""),
   (["Reeves-Princess-Box.3mf", "Princess-Box-Tall.3mf"], "Reeves-Princess-Box", MW + "1389460-princess-box-with-crown", ""),
   (["Monocle_and_Chain_v2.3mf"], "Monocle_and_Chain_v2", MISSING, "\"Monocle and Chain Costume Prop\" by Gragnar"),
  ],
  "Wall-Art": [
   (["Floral-Letters/"], "A_thru_E_3mf", MW + "1810830", "Big floral letters for the kids' wall art (A–E, R–S, T–W)"),
  ],
  "Accessories": [
   (["Macaron_printfile.3mf"], "Macaron_printfile", MW + "1091700-clicky-heart-macaron-keychain#profileId-1464959", ""),
   (["PeepEarrings/"], "Peeps 1", MISSING, ""),
  ],
 },
 "Holidays": {
  "_desc": "Seasonal and holiday prints.",
  "Halloween": [
   (["10+Pumpkins.3mf"], "10+Pumpkins", MW + "679857-halloween-2-pumpkin-concepts-v2#profileId-1869298", ""),
   (["Flexi+skeleton+-70.3mf"], "Flexi+skeleton+-70", MW + "692453-flexi-skeleton#profileId-631718", ""),
   (["Slinky+Ghosts.3mf"], "Slinky+Ghosts", MW + "208309-slinky-ghosts-3-sizes#profileId-228342", ""),
   (["Witch+Buddy.3mf"], "Witch+Buddy", MW + "1770361-halloween-witches-hat-articualted-desk-buddy#profileId-1884660", ""),
   (["Halloween-Guillotine-2Color.3mf", "Halloween-Guillotine-Front.3mf"], "Halloween-Guillotine-2Color", MW + "3336760", "Two-tone bench and front-only profiles"),
   (["Little_Monster_Potion_Lab_SUPPORTED.3mf"], "Little_Monster_Potion_Lab_SUPPORTED", MISSING, "\"Little Monster Potion Lab\" by packNsnap. Pretend-play potion kit"),
  ],
  "Christmas": [
   (["Elf Meta Quest 2 and 3 - 2025 Update.3mf"], "Elf Meta Quest 2 and 3 - 2025 Update", MW + "855432-elf-meta-quest-2-3-vr-headsets", "Elf on the Shelf"),
   (["Elf+on+the+shelf+crutches+an+cast.3mf"], "Elf+on+the+shelf+crutches+an+cast", MW + "1944685-elf-on-the-shelf-crutches-and-leg-cast", "Elf on the Shelf"),
   (["Elf Weight Bench.3mf"], "Elf Weight Bench", MW + "1827114-elf-on-the-shelf-weight-bench-weights-kettlebell", "Elf on the Shelf"),
   (["Six+Seveeeeen+-+For+the+win.3mf"], "Six+Seveeeeen+-+For+the+win", MW + "2036320-67-six-seven-elf-on-the-shelf-tree-ornament", "Elf on the Shelf"),
   (["Elf_on_the_Shelf_Dumpling_Costume.3mf"], "Elf_on_the_Shelf_Dumpling_Costume", MISSING, "\"Elf on the Shelf Dumpling Costume\" by Topher"),
   (["elf_on_the_shelf_butter_done.3mf"], "elf_on_the_shelf_butter_done", MISSING, "\"Elf on the shelf Santa's Butter Squishy Costume\" by Ada & K"),
   (["needoh_elf_outfit.3mf"], "needoh_elf_outfit", MISSING, "\"NeeDoh Elf on the Shelf outfit\" by The Printcess Diaries"),
   (["elf_sign.3mf"], "elf_sign", MISSING, "\"I'm back! Elf sign\" by KS"),
   (["im_back_elf.3mf"], "im_back_elf", MISSING, "\"Elf on the Shelf I'm Back\" by Orlena Prints"),
   (["advent_calendar_compact_size_new.3mf", "advent_calendar_(multipart_drawers).3mf"], "advent_calendar_compact_size_new", MW + "798608", "House advent calendar, compact and multipart-drawer profiles"),
   (["FullGingerbreadHouse+3mf.3mf"], "FullGingerbreadHouse+3mf", MW + "1990972", "Mini gingerbread house toy storage"),
   (["Christmas_Reindeer_Fidget_Clicker_by_Bluverie_Studio.3mf"], "Christmas_Reindeer_Fidget_Clicker_by_Bluverie_Studio", MW + "2007514", "Rudolph fidget clicker"),
   (["angry+grinch.3mf"], "angry+grinch", MISSING, "Grinch figure, no metadata in file"),
  ],
  "Easter": [
   (["PassThroughEasterEgg-SinglePlate.3mf"], "PassThroughEasterEgg-SinglePlate", MW + "1209241-impossible-passthrough-easter-egg-fidget#profileId-1296136", ""),
  ],
 },
 "Sports-Teams": {
  "_desc": "Gear for favorite teams, one folder per team.",
  "Phillies": [
   (["Phillies_Cooler_Koozie_Std_12oz.3mf"], "Phillies_Cooler_Koozie_Std_12oz", MW + "2687171-philadelphia-phillies-igloo-cooler-koozie#profileId-3013986", "Modified with parts from the original model"),
   (["poop.3mf"], "poop", MW + "2127979-phillies-p00p-ornament#profileId-2304060", "Used as a door sign"),
  ],
 },
 "Recreation": {
  "_desc": "Travel, drinks and coolers, golf, games, novelty items and gifts.",
  "Travel": [
   (["PassportHolder/"], "10mm", PR + "617757-family-passport-caseholder-with-id-slot-and-airtag", "Several thicknesses (5 to 25 mm), plus split versions I made in Blender"),
   (["LuggageTag/"], "Tag_Generator", OWN, "OpenSCAD tag generator"),
   (["Dr.Squatch Soap Box.3mf"], "Dr.Squatch Soap Box", MW + "750249-dr-squatch-soap-bar-travel-box", ""),
   (["Gallon Jug Cup Holder Adaptor.3mf"], "Gallon Jug Cup Holder Adaptor", MW + "1534511-milk-crate-gallon-jug-cup-holder-adapter", "Milk-crate car adapter"),
   (["Half Gallon Jug Cup Holder Adaptor.3mf"], "Half Gallon Jug Cup Holder Adaptor", OWN, "Adapted from the gallon version above"),
  ],
  "Drinks-Coolers": [
   (["CAN BUDDY DELUX - CLIKER.3mf"], "CAN BUDDY DELUX - CLIKER", MW + "1578015-can-buddy-delux-click-model#profileId-1660410", ""),
   (["sliding beer_cover.3mf"], "sliding beer_cover", PR + "928800-beer-can-lidsoda-can-lidbug-cover-no-supports-need", ""),
   (["Yeti-Loader/"], "Yeti-Loader", OWN, "Holds a Yeti bag cooler open while loading it"),
   (["CirkulHolderWithDripTray.stl"], "CirkulHolderWithDripTray", TV + "5392813", "Holds Cirkul water bottle cartridges"),
   (["GatoradeClip/"], "GatoradeGXClip", PR + "714233-gatorade-gx-bottle-clip", "Includes a scaled STL"),
  ],
  "Golf": [
   (["GolfTeeHolder/"], "TeeHolder", MW + "456001", "Includes my loop variants (`TeeHolder-loop*.stl`, Blender source). Link found by search, please verify"),
  ],
  "Games": [
   (["uno_case_v3_makerworld.3mf"], "uno_case_v3_makerworld", MW + "2546452", "UNO card case"),
   (["Quest_3_HandStrap.3mf"], "Quest_3_HandStrap", MISSING, "\"Quest 3 and Quest 3S Controller HandStrap\" by ImOkAtThisGame, a remix of [Thingiverse 6291831](" + TV + "6291831)"),
  ],
  "Novelty-Gifts": [
   (["Mr.Dickie_KeyRing.3mf", "Mr.Dickie_KeyRing.stl"], "Mr.Dickie_KeyRing", PR + "604909-articulated-pipi-key-ring", ""),
   (["Zig_Zag_Pencil_Illusion.3mf"], "Zig_Zag_Pencil_Illusion", MW + "1367313", ""),
   (["Tom-Nicole-Mexico.stl"], "Tom-Nicole-Mexico", OWN, "Photo lithophane (see `3D-Printer/Printing-Tools/Lithophane-Template.3mf`)"),
  ],
 },
}

NAMES = {"Bambu-P1S": "Bambu P1S", "Printing-Tools": "Printing Tools", "Desk-Office": "Desk & Office",
         "General-Storage": "General Storage", "Smart-Home": "Smart Home", "Fidgets-Flexi": "Fidgets & Flexi",
         "Toys-Props": "Toys & Props", "Wall-Art": "Wall Art", "Drinks-Coolers": "Drinks & Coolers", "Novelty-Gifts": "Novelty & Gifts",
         "Sports-Teams": "Sports Teams", "3D-Printer": "3D Printer"}
def name(n): return NAMES.get(n, n)

ORDER = ["3D-Printer", "Home", "Organization", "Tech", "Kids", "Holidays", "Sports-Teams", "Recreation"]


def url(path: str) -> str:
    return quote(path)


def source_cell(src: str | None) -> str:
    if src is MISSING:
        return "❓ **Missing**"
    if src == OWN:
        return "Original design"
    if src == PERPLEXING:
        return f"[Perplexing Labs generator]({src})"
    host = "MakerWorld" if "makerworld" in src else "Printables" if "printables" in src else "Thingiverse" if "thingiverse" in src else "Link"
    return f"[{host}]({src})"


def write_sub(cat: str, sub: str, rows) -> list[str]:
    folder = ROOT / cat / sub
    lines = [f"# {name(sub)}", "", f"[← {cat}](../README.md)", "",
             "| Preview | Download | Source | Notes |", "| :---: | --- | --- | --- |"]
    problems = []
    for files, img, src, notes in rows:
        for f in files:
            if not (folder / f.rstrip("/")).exists():
                problems.append(f"missing file {cat}/{sub}/{f}")
        img_path = f"images/{img}.jpg"
        if (folder / img_path).exists():
            prev = f'<img src="{url(img_path)}" width="150">'
        else:
            prev = ""
            problems.append(f"missing image {cat}/{sub}/{img_path}")
        links = "<br>".join(
            f"[{f.rstrip('/')}/]({url(f.rstrip('/'))})" if f.endswith("/") else f"[{f}]({url(f)})" for f in files)
        lines.append(f"| {prev} | {links} | {source_cell(src)} | {notes} |")
    (folder / "README.md").write_text("\n".join(lines) + "\n")
    return problems


def main():
    problems = []
    root_lines = ["# 3d-printing", "", "3D print files I've found useful, organized by category.",
                  "Each folder has a README with previews, download links and the original source.", "",
                  "To add prints, see the instructions at the top of `scripts/generate_readmes.py`.", ""]
    for cat in ORDER:
        subs = {k: v for k, v in DATA[cat].items() if not k.startswith("_")}
        cat_lines = [f"# {name(cat)}", "", "[← All categories](../README.md)", "", DATA[cat]["_desc"], ""]
        root_lines.append(f"## [{name(cat)}]({cat}/README.md)")
        root_lines.append("")
        root_lines.append(DATA[cat]["_desc"])
        root_lines.append("")
        for sub, rows in subs.items():
            problems += write_sub(cat, sub, rows)
            cat_lines.append(f"- [{name(sub)}]({sub}/README.md) ({len(rows)})")
            root_lines.append(f"- [{name(sub)}]({cat}/{sub}/README.md)")
        root_lines.append("")
        (ROOT / cat / "README.md").write_text("\n".join(cat_lines) + "\n")
        # any model files not covered by a row?
        for subdir in (ROOT / cat).iterdir():
            if not subdir.is_dir():
                continue
            if subdir.name not in subs:
                problems.append(f"subfolder without README data: {subdir}")
                continue
            covered = {f.rstrip("/") for row in subs[subdir.name] for f in row[0]}
            for p in subdir.iterdir():
                if p.name in ("README.md", "images"):
                    continue
                if p.name not in covered:
                    problems.append(f"not listed: {cat}/{subdir.name}/{p.name}")
    (ROOT / "README.md").write_text("\n".join(root_lines))
    for p in sorted(ROOT.iterdir()):
        if p.is_file() and p.suffix.lower() in (".3mf", ".stl", ".step", ".scad", ".blend"):
            problems.append(f"loose file in repo root: {p.name}")
    print("\n".join(problems) or "no problems")


if __name__ == "__main__":
    main()
