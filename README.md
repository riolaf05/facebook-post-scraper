# Guida Facebook Graph API: Token Pagina, Post e Commenti

Questa guida spiega come ottenere un Page Access Token per la tua pagina Facebook usando `/me/accounts`, e come recuperare post e commenti con la Graph API (es. v20.0). È pensata come README generico, pronto da copiare in un repository.[web:9][web:5]

## Prerequisiti

- Account su Meta for Developers: https://developers.facebook.com  
- App creata (tipo **Consumer**) nella dashboard.  
- Sei amministratore della pagina Facebook di cui vuoi leggere i dati.  
- App in modalità Sviluppo (basta se usi solo il tuo utente) o in Live con permessi approvati per uso in produzione.[web:9][web:36]

## 1. Creare l’app e configurare i permessi

1. Vai su **My Apps** → **Create App** e scegli tipo **Consumer**.  
2. Completa i dati base dell’app (nome, email, ecc.).  
3. Nella sezione **App Review → Permissions and Features**, aggiungi i permessi:
   - `pages_show_list`
   - `pages_read_engagement`
   - (opzionale o alternativo) `pages_read_user_content`  
4. Per accesso a contenuti pubblici delle pagine in produzione, richiedi la feature **Page Public Content Access**.[web:36][web:38]

> Nota: In modalità sviluppo, questi permessi funzionano senza review solo per utenti con ruolo **Admin / Developer / Tester** dell’app.[web:36]

## 2. Ottenere un User Access Token

Puoi usare il **Graph API Explorer**: https://developers.facebook.com/tools/explorer

1. Seleziona in alto la tua app.  
2. Clicca su **Get User Access Token**.  
3. Seleziona gli scope:
   - `pages_show_list`
   - `pages_read_engagement`  
4. Conferma il login con il tuo account Facebook.  
5. Copia l’**User Access Token** generato.[web:9][web:36]

Opzionale: usa lo strumento **Access Token Debugger** per verificare permessi e scadenza.[web:9]

## 3. Ottenere il Page Access Token con `/me/accounts`

Per ottenere il token specifico della pagina:

- Endpoint:  
  `GET https://graph.facebook.com/v20.0/me/accounts?access_token={USER_TOKEN}`  

La risposta conterrà un array di pagine tra cui quelle di cui sei admin, ad esempio:[web:1][web:27]

```json
{
  "data": [
    {
      "access_token": "PAGE_TOKEN",
      "id": "100090685541653",
      "name": "Nome Pagina"
    }
  ]
}
```

## Sensiment Analysis

Vedi [text](https://github.com/Pinperepette/italian_sentiment).