import json
d=json.load(open('/workspace/shelf/data.json'))
CK="2026-12-28"
def line(head, body):
    return head, body
rows={
 'single-door': dict(
   head="Clears the numbers, no clean photograph yet",
   body=("The Haier 190 L direct cool 4 star clears the floor at 4.4 from 30,322 ratings on the Flipkart listing that carries the Rs 16,790 price, "
         "but no clean photograph of the unit is published anywhere I can read: every Flipkart frame is a printed board, Haier's own image host refuses requests from this environment, and Croma returns nothing for the model. "
         "The frame wanted is the maker's plain white-ground front-on studio shot of the whole unit, at least 1000 px on the long edge, no board and no badge.")),
 'double-door': dict(
   head="Clears the numbers, no clean photograph yet",
   body=("The Samsung 256 L frost-free convertible clears the floor at 4.4 from 47,619 ratings on the Flipkart listing that carries the Rs 33,490 price, but it publishes no clean photograph. "
         "Samsung's own gallery for this model is rendered on a black ground, which cannot go on a white card without painting the background out, and every Flipkart frame is a printed board. "
         "Know that the 256 L and the 236 L convertible share the same 4.4 / 47,619: so 4.4 from 47,619 is the count across both the 236 L and 256 L listings, not this model's own. "
         "The frame wanted is a white-ground front-on studio shot of the whole unit, at least 1000 px, from Samsung's page or Croma's studio set.")),
 'convertible': dict(
   head="Clears the numbers, no clean photograph yet",
   body=("The Samsung 236 L frost-free convertible clears the floor at 4.4 from 47,619 ratings on the Flipkart listing that carries the Rs 29,490 price, but it publishes no clean photograph. "
         "Samsung's gallery for it is a black-ground render and Flipkart's frames are printed boards. "
         "The 4.4 from 47,619 is the count across both the 236 L and 256 L listings, not this model's own. "
         "The frame wanted is a white-ground front-on studio shot of the whole unit, at least 1000 px.")),
 'side-by-side': dict(
   head="Clears the numbers, no clean photograph yet",
   body=("The Voltas Beko 472 L INOX side-by-side clears the floor at 4.4 from 4,008 ratings on the Flipkart listing that carries the Rs 50,643 price. "
         "Voltas Beko does publish a clean white-ground 1000 px studio shot, but of the RSB495XPE, and this listing is RSB495/FPV300RXID, so that frame is not proven to be this exact unit and is not used. "
         "The frame wanted is the same white-ground studio shot for RSB495/FPV300RXID, which the maker's own product page should carry once the code is matched.")),
}
for g in d['groups']:
    for c in g['categories']:
        if c['slug']=='refrigerators':
            for b in c['branches']:
                r=rows.get(b['slug'])
                if r:
                    b['emptyHead']=r['head']; b['empty']=r['body']
            print(c['name'],[(b['slug'], 'emptyHead' in b) for b in c['branches']])
json.dump(d,open('/workspace/shelf/data.json','w'),indent=1)
print('written')
