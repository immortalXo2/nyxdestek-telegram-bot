# NYXDESTEK Telegram Bot

## Proje Hakkında
NYXDESTEK, kullanıcıların ürünleri satın alabileceği, ödeme yapabileceği, lisans kodları alabileceği ve destek talep edebileceği bir Telegram botudur. Bu bot, kullanıcı deneyimini geliştirmek için çeşitli özellikler sunmaktadır.

## Özellikler
1. **Ürün Tanıtımı**
   - Kullanıcılar `/start` komutuyla hoş geldin mesajı alır.
   - Ürün listesi: isim, açıklama, fiyat.
   - Tıklanabilir “Satın Al” butonları.

2. **Ödeme Bilgilendirme Sistemi**
   - IBAN bilgisi gönderme.
   - Ödeme yaptıktan sonra kullanıcıdan dekont isteme.
   - Admin’e otomatik bildirim (dekont ve kullanıcı bilgisiyle).

3. **Lisans Gönderme (Otomatik / Manuel)**
   - Ödeme onaylandıktan sonra lisans kodu gönderme (manuel veya otomatik sistem).
   - Admin panelinden lisans kodu tanımlama ve dağıtım.

4. **Destek Sistemi**
   - Kullanıcının "yardım" istemesiyle destek talepleri oluşturma.
   - Admin ile kullanıcı arasında canlı destek sohbeti.
   - SSS (Sıkça Sorulan Sorular) listesi gösterme.

5. **Güvenlik & Yönetim Paneli**
   - Admin kimlik kontrolü (sadece admin komutları kullanabilir).
   - Kullanıcı engelleme (spam koruması için).

## Kurulum
1. Gerekli kütüphaneleri yüklemek için `requirements.txt` dosyasını kullanın:
   ```
   pip install -r requirements.txt
   ```

2. Botunuzu başlatmak için `src/main.py` dosyasını çalıştırın:
   ```
   python src/main.py
   ```

## Kullanım
- Bot ile etkileşim kurmak için Telegram uygulamasında botunuzu bulun ve `/start` komutunu gönderin.
- Ürünleri görüntülemek ve satın almak için ilgili komutları kullanın.
- Ödeme işlemleri ve lisans kodları için gerekli adımları takip edin.
- Destek talepleri oluşturmak için yardım isteyin.

## Katkıda Bulunma
Bu projeye katkıda bulunmak isterseniz, lütfen bir pull request oluşturun veya sorunları bildirin.

## Lisans
Bu proje MIT Lisansı altında lisanslanmıştır. Daha fazla bilgi için lütfen LICENSE dosyasını kontrol edin.