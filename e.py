s=open('g.py').read()
pic="""<section class="split"><img src="lead.jpg" alt="SoCal-Snap founder at the new factory site" loading="lazy" style="width:100%;max-width:400px;margin:auto"><div>"""
home=pic+"""<h2>Meet our founder</h2><p>He started SoCal-Snap and still runs it day to day, driving the fast growth of the company from rooftops to factories to desert arrays.</p>'''+btn('about','Read his story')+'''</div></section>"""
about=pic+"""<h2>Our founder, still at the helm</h2><p>Our founder began with a simple frustration: upgrading a rooftop solar system meant tearing it apart. He set out to design a mount that stays put while the panel clicks in and out, and that idea became the SoCal-Snap system.</p><p>He still runs daily operations. Most weeks take him from the production line to the Inland Empire construction site, plans in hand, and out to Borrego Springs.</p><p>Under his leadership the company has grown from home installations into panel manufacturing and energy production, while keeping quality, a happy team and local giving at the center.</p></div></section>"""
a="{split('borrego.jpg','Solar array and substation in the desert'"
i=s.index(a); j=s.index("\n",i)
line=s[i:j]; assert line.endswith("''')")
s=s[:j-4]+home+"''')"+s[j:]
k="'<h2>Where we give</h2>'";assert k in s
s=s.replace(k,"'''"+about+"'''+"+k)
s=s.replace('SoCal-Snap project lead on site','SoCal-Snap founder on site')
open('g.py','w').write(s)
