from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests
import json
from datetime import datetime

while 1:
    driver = webdriver.Chrome()

    # Discord Webhook URL
    DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1429496611645423638/ZSUJ5JT5BMyCgjgzeGcvTpzqR2oA8LFVFlKKZ4zfj9xC1TgQhsTXmuL8kSCHrtKW_Bj0"

    def send_discord_notification(message, mention_everyone=True):
        """Discord kanalına bildirim gönderir"""
        try:
            # Zaman damgası ekle
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Everyone mention ekle
            if mention_everyone:
                message = f"@everyone\n{message}"

            # Webhook payload'u hazırla
            payload = {
                "content": message,
                "embeds": [{
                    "title": "🤖 42 Otomasyon Bildirimi",
                    "description": message,
                    "color": 0x00ff00,  # Yeşil renk
                    "timestamp": datetime.now().isoformat(),
                    "footer": {
                        "text": "42 Otomasyon Bot"
                    }
                }]
            }

            # Discord'a gönder
            response = requests.post(DISCORD_WEBHOOK_URL, json=payload)

            if response.status_code == 204:
                print(f"✅ Discord bildirimi gönderildi: {timestamp}")
            else:
                print(f"❌ Discord bildirimi gönderilemedi. Status: {response.status_code}")

        except Exception as e:
            print(f"❌ Discord bildirim hatası: {str(e)}")

    def send_success_notification(action, details=""):
        """Başarılı işlemler için bildirim"""
        message = f"✅ **BAŞARILI İŞLEM**\n🎯 **Aksiyon:** {action}\n📝 **Detay:** {details}\n⏰ **Zaman:** {datetime.now().strftime('%H:%M:%S')}"
        send_discord_notification(message)

    def send_error_notification(action, error_msg):
        """Hata durumları için bildirim"""
        message = f"❌ **HATA OLUŞTU**\n🎯 **Aksiyon:** {action}\n🚨 **Hata:** {error_msg}\n⏰ **Zaman:** {datetime.now().strftime('%H:%M:%S')}"
        send_discord_notification(message)
    """     closebutton = driver.find_element(By.XPATH, "/html/body/div[5]/div/img")
        closebutton.click()
        time.sleep(3)
        loginbutton = driver.find_element(By.XPATH, "/html/body/div[1]/div[1]/header/div[2]/div/div/div[2]/div/a")
        loginbutton.click()
        time.sleep(3) """


    def click_confirm():
        try:
            driver.find_element(By.XPATH, "/html/body/div[5]/div/div/div[3]/button[2]").click()
            time.sleep(3)
            send_success_notification("Confirm Butonu", "Onay butonu başarıyla tıklandı! ✅")
        except Exception as e:
            send_error_notification("Confirm Butonu", str(e))
            raise e


    def login():
        try:
            # Sayfaya git
            driver.get("https://apply.42istanbul.com.tr/users/sign_in")
            time.sleep(3)

            send_success_notification("Sayfa Yükleme", "42 Istanbul login sayfası açıldı")

            emailinput = driver.find_element(By.XPATH, "/html/body/div[3]/div[2]/div[2]/form/div[1]/div[1]/input")
            emailinput.send_keys("hakanyargici@outlook.com")
            time.sleep(3)

            passwordinput = driver.find_element(By.XPATH, "/html/body/div[3]/div[2]/div[2]/form/div[1]/div[2]/input")
            passwordinput.send_keys("Xd123asdxd**")
            time.sleep(3)

            loginbutton = driver.find_element(By.XPATH, "/html/body/div[3]/div[2]/div[2]/form/div[2]/input")
            loginbutton.click()
            time.sleep(3)

            send_success_notification("Login İşlemi", "Başarıyla giriş yapıldı! 🎉")

        except Exception as e:
            send_error_notification("Login İşlemi", str(e))
            raise e

    def list_group_items():
        """list-group-item class'ına sahip tüm elementleri listeler"""
        try:
            # Tüm list-group-item elementlerini bul
            elements = driver.find_elements(By.CLASS_NAME, "list-group-item")

            print(f"Toplam {len(elements)} adet 'list-group-item' elementi bulundu:")
            print("-" * 50)

            for i, element in enumerate(elements, 1):
                try:
                    # Element bilgilerini al
                    text = element.text.strip()
                    tag_name = element.tag_name

                    # Element görünür mü kontrol et
                    is_displayed = element.is_displayed()

                    print(f"{i}. Element:")
                    print(f"   Tag: {tag_name}")
                    print(f"   Text: {text[:100]}..." if len(text) > 100 else f"   Text: {text}")
                    print(f"   Görünür: {'Evet' if is_displayed else 'Hayır'}")

                    # type=submit olan butonları ara
                    try:
                        submit_buttons = element.find_elements(By.XPATH, ".//input[@type='submit'] | .//button[@type='submit']")

                        if submit_buttons:
                            print(f"   {len(submit_buttons)} adet submit butonu bulundu")

                            for j, submit_btn in enumerate(submit_buttons, 1):
                                try:
                                    # Buton görünür ve tıklanabilir mi kontrol et
                                    if submit_btn.is_displayed() and submit_btn.is_enabled():
                                        btn_text = submit_btn.get_attribute('value') or submit_btn.text or 'Metin yok'

                                        # "Bekleme listesi aboneliğinden çıkın" kontrolü
                                        if "Bekleme listesi aboneliğinden çıkın" in btn_text:
                                            print(f"   Submit Buton {j}: '{btn_text}' - ATLANILIYOR (Bekleme listesi çıkış butonu)")
                                            send_success_notification(
                                                "Submit Buton Atlandı", 
                                                f"Element {i} - Buton: '{btn_text}' atlandı (Bekleme listesi çıkış butonu) ⏭️"
                                            )
                                            continue
                                        
                                        print(f"   Submit Buton {j}: '{btn_text}' - Tıklanıyor...")

                                        submit_btn.click()
                                        time.sleep(2)  # Tıklama sonrası kısa bekleme
                                        print(f"   Submit Buton {j}: Başarıyla tıklandı!")

                                        # Discord bildirimi gönder
                                        send_success_notification(
                                            "Submit Buton Tıklama", 
                                            f"Element {i} - Buton: '{btn_text}' başarıyla tıklandı! 🎯"
                                        )
                                        click_confirm()
                                    else:
                                        print(f"   Submit Buton {j}: Tıklanamaz durumda")

                                except Exception as btn_error:
                                    print(f"   Submit Buton {j} tıklama hatası: {str(btn_error)}")
                                    send_error_notification("Submit Buton Tıklama", f"Element {i} - Buton {j}: {str(btn_error)}")
                        else:
                            print("   Submit butonu bulunamadı")

                    except Exception as search_error:
                        print(f"   Submit butonu arama hatası: {str(search_error)}")
                        send_error_notification("Submit Buton Arama", f"Element {i}: {str(search_error)}")

                    # Eğer element bir link ise href'ini al
                    if tag_name == 'a':
                        href = element.get_attribute('href')
                        if href:
                            print(f"   Link: {href}")

                    print("-" * 30)

                except Exception as e:
                    print(f"{i}. Element - Hata: {str(e)}")
                    send_error_notification("Element İşleme", f"Element {i}: {str(e)}")
                    print("-" * 30)

        except Exception as e:
            print(f"Elementler bulunamadı veya hata oluştu: {str(e)}")
            send_error_notification("List Group Items", str(e))

    login()

    # list-group-item elementlerini listele
    list_group_items()
    send_discord_notification("İşlem tamamlandı.", "Tüm işlemler başarılı bir şekilde tamamlandı.")
    time.sleep(60*30)
