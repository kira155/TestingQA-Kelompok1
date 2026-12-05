"""Pemeriksaan tambahan navigasi, master data dan histori pada DB praktikum kosong."""
import argparse
import json
import os
from pathlib import Path
import secrets

from playwright.sync_api import sync_playwright
from browser_cases import Case,expect
from environment import assets, open_db, restrict_route, seed, servers

def main(args):
    if os.environ.get('CLEANING_DB_NAME')!='cleaning_qa_extra':
        raise ValueError('Gunakan database kosong cleaning_qa_extra.')
    args.out.mkdir(exist_ok=True,parents=True)
    files=assets(args.cache)
    password=secrets.token_urlsafe(20)
    rows=[]
    with open_db() as db, servers() as hosts, sync_playwright() as pw:
        seed(db,password)
        opts={'executable_path':os.environ['QA_CHROMIUM']} if os.getenv('QA_CHROMIUM') else {}
        browser=pw.chromium.launch(**opts)
        ctx=browser.new_context(viewport={'width':1280,'height':850})
        ctx.route('**/*',lambda route:restrict_route(route,files))
        page=ctx.new_page()
        c=Case(page,hosts[0],db,password)
        c.login('qa_admin')
        def check(id,exp,obs):
            rows.append({'ID':id,'Harapan':exp,'Aktual':obs,'Status':'PASS' if exp==obs else 'FAIL'})
        for width in [767,768,769]:
            page.set_viewport_size({'width':width,'height':850})
            page.goto(hosts[0]+'pages/dashboard.php')
            # Tunggu transisi CSS selesai sebelum mengukur posisi elemen.
            page.locator('#sidebar').evaluate("e=>Promise.all(e.getAnimations().map(a=>a.finished))")
            menu=page.locator('#sidebar a[href$=\"stok.php\"]').bounding_box()
            nav=bool(menu and menu['x']>=0 and menu['x']+menu['width']<=width)
            toggle=page.locator('#sidebarToggle').is_visible()
            check('NAV-'+str(width),{'menu_tampak':width>=768,'tombol_tampak':width<768},{'menu_tampak':nav,'tombol_tampak':toggle})
            if width==768:page.screenshot(path=args.out/'navigasi-768.png')
        page.set_viewport_size({'width':1280,'height':850})
        c.go('Barang Masuk')
        page.locator('.barang-clickable[data-nama="Kifa"]').first.click()
        img=page.locator('#detailGambar')
        img.wait_for(state='visible')
        src=img.get_attribute('src')
        resp=ctx.request.get(hosts[0].split('/cleaning/')[0]+src,max_redirects=0)
        if resp.status==200: img.evaluate("e=>e.decode().catch(()=>{})")
        check('IMG-01',{'http':200,'gambar_terbaca':True},{'http':resp.status,'gambar_terbaca':img.evaluate('e=>e.complete && e.naturalWidth>0')})
        page.locator('#modalDetailBarang').evaluate('''async e=>{
            await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
            await Promise.all(e.getAnimations({subtree:true}).map(a=>a.finished.catch(()=>{})));
        }''')
        page.screenshot(path=args.out/'detail-barang.png',animations='disabled')
        c.go('Kelola User')
        add=page.locator('form').filter(has=page.locator('input[value="tambah_user"]'))
        modal=add.locator('xpath=ancestor::*[contains(concat(" ", normalize-space(@class), " "), " modal ")][1]')
        ident=modal.get_attribute('id')
        page.locator(f'[data-bs-target="#{ident}"]').click()
        add.locator('[name=username]').fill('qa_staff_baru')
        userpass=secrets.token_urlsafe(15)
        add.locator('[name=password]').fill(userpass)
        add.locator('[name=role]').select_option('staff')
        add.locator('[type=submit]').click()
        role=c.scalar("SELECT role FROM users WHERE username='qa_staff_baru'")
        check('USR-01','staff',role)
        c.go('Kelola Barang')
        kifa=c.scalar("SELECT id_barang FROM barang WHERE nama_barang='Kifa'")
        uid=c.scalar("SELECT id_user FROM users WHERE username='qa_admin'")
        with db.cursor() as cur:
            for _ in range(2):
                cur.execute("INSERT INTO transaksi(id_barang,id_user,jenis,qty,tanggal,notes) VALUES (%s,%s,'keluar',1,CURDATE(),'Pemakaian rutin')",(kifa,uid))
        c.go('Kelola Barang')
        row=page.locator('tr.slide-in').filter(has=page.get_by_text('Kifa',exact=True))
        saldo=int(row.locator('.stock-indicator span').inner_text())
        diminta=int(row.locator('td .badge.bg-warning').inner_text())
        check('LED-01',{'saldo':7,'diminta':4},{'saldo':saldo,'diminta':diminta})
        before=c.query("SELECT id_transaksi,qty FROM transaksi WHERE id_barang=%s ORDER BY id_transaksi",(kifa,))
        token=c.field('csrf_token').input_value()
        blocked=ctx.request.post(hosts[0]+'actions/barang_action.php',form={'action':'hapus_barang','id_barang':str(kifa),'csrf_token':token},max_redirects=0)
        after=c.query("SELECT id_transaksi,qty FROM transaksi WHERE id_barang=%s ORDER BY id_transaksi",(kifa,))
        check('HIS-01',[302,1,True],[blocked.status,c.scalar('SELECT COUNT(*) FROM barang WHERE id_barang=%s',(kifa,)),after==before])
        audit=ctx.request.post(hosts[0]+'actions/admin_action.php',form={'action':'bersihkan_data_kotor','csrf_token':token},max_redirects=0)
        after=c.query("SELECT id_transaksi,qty FROM transaksi WHERE id_barang=%s ORDER BY id_transaksi",(kifa,))
        check('HIS-02',[302,True,2],[audit.status,after==before,c.scalar("SELECT COUNT(*) FROM transaksi WHERE id_barang=%s AND notes='Pemakaian rutin'",(kifa,))])
        browser.close()
    (args.out/'hasil.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n')
    print([(r['ID'],r['Status']) for r in rows])
    return int(any(r['Status']!='PASS' for r in rows))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    raise SystemExit(main(p.parse_args()))
