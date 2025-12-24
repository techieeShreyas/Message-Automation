import pyautogui as pygui
import time
import pytesseract
from CONTACTS import contacts

print(f"Total number of contacts are: {len(contacts)}")

pygui.press('win')
pygui.write('whatsapp', interval=.2)
pygui.press('enter')
pygui.press(['win', 'up'])
time.sleep(2)

for contact in contacts:
    pygui.click(651, 184, interval=.4)
    print(contact)
    pygui.click(573, 181, interval=.4)
    pygui.write(contact, interval=.2)
    pygui.press('enter')
    time.sleep(1)

    # checking if contact exist ?
    img=pygui.screenshot(region=(220, 350, 375, 70))
    text = pytesseract.image_to_string(img)
    time.sleep(2)
    if("No chats, contacts or messages found" not in  text ):
        pygui.write('This is an automated msg. Please follow www.bachpankart.com', 0.03)
        time.sleep(.3)
        pygui.press('enter')

pygui.click(1885, 13, interval=.3)



