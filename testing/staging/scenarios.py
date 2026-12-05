"""Kasus regresi, cek ulang temuan, alur ujung ke ujung dan filter status."""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
import os
import subprocess
import threading

import requests
from bs4 import BeautifulSoup
from browser_cases import PAGES, expect, yes
from environment import ROOT

def registration(ctx, user):
    return ctx.scalar('SELECT role FROM users WHERE username=%s',(user,))

def button(locator):
    locator.click()
    return 'Tombol diklik'

def current(ctx):
    return urlparse(ctx.p.url).path

def viewport(ctx,w):
    ctx.p.set_viewport_size({'width':w,'height':850})
    expect(ctx.p.evaluate('innerWidth'),w)
    return f'{w} × 850 px'

def visible_footer(ctx, width):
    foot=ctx.p.locator('footer')
    foot.scroll_into_view_if_needed()
    metrics=foot.evaluate("""e=>{
        const r=e.getBoundingClientRect(), c=document.querySelector('#content').getBoundingClientRect();
        const b=e.querySelector('.app-footer-name').getBoundingClientRect();
        return {left:r.left,right:r.right,brandWidth:b.width,brandHeight:b.height,top:r.top,contentBottom:c.bottom}
    }""")
    yes(foot.is_visible() and metrics['left']>=-1 and metrics['right']<=width+1 and
        metrics['top']>=metrics['contentBottom']-1 and metrics['brandHeight']>0 and metrics['brandWidth']>60,str(metrics))
    return f"footer x={metrics['left']:.0f}–{metrics['right']:.0f}, tinggi nama {metrics['brandHeight']:.0f} px"

def title_box(ctx):
    title=ctx.p.locator('h1 a')
    title.scroll_into_view_if_needed()
    r=title.evaluate("""e=>{const range=document.createRange(); range.selectNodeContents(e);
      const rect=range.getBoundingClientRect(), form=document.querySelector('.formbg').getBoundingClientRect();
      return [rect.x, rect.right, rect.bottom, form.top, innerWidth]}""")
    yes(title.is_visible() and 'Cleaning Service System' in title.inner_text() and r[0]>=-1
        and r[1]<=r[4]+1 and r[2]<=r[3]+1,str(r))
    return f'judul x={r[0]:.0f}–{r[1]:.0f} dari {r[4]} px, jarak dari form {r[3]-r[2]:.0f} px'

def regression(n,c,repeat):
    p=c.p
    if n==1:
        yield 'MasukAkun',c.login('qa_staff')
        for name in ('Dashboard','Stok Barang','Permintaan Barang','Barang Masuk','Barang Keluar'):
            c.menu(name)
            footer=p.locator('footer').inner_text()
            yes('Cleaning Stock Management' in footer and 'kelompok' not in footer.lower(),footer)
            yield 'CekTampilan',name+' • '+footer.replace('\n',' ')
    elif n==2:
        c.go('Login')
        txt=p.locator('footer').inner_text()
        yes('Cleaning Stock Management' in txt and str(date.today().year) in txt and 'kelompok' not in txt.lower(),txt)
        yield 'CekTampilan',txt.replace('\n',' ')
    elif n==3:
        c.go('Dashboard')
        for w in (375,768):
            yield 'UbahViewport',viewport(c,w)
            yield 'PeriksaElemen',visible_footer(c,w)
    elif n==4:
        c.go('Dashboard')
        yield 'UbahViewport',viewport(c,375)
        toggle=p.locator('#sidebarToggle')
        for op,action,opened in [('KlikTombol',lambda:button(toggle),True),
                                 ('TekanTombol',lambda:p.keyboard.press('Escape'),False)]:
            action()
            yield op, 'Menu diklik' if opened else 'Escape ditekan'
            expect(toggle.get_attribute('aria-expanded'),str(opened).lower())
            expect(p.locator('#sidebar').evaluate("e=>e.classList.contains('show')"),opened)
            yield 'PeriksaElemen','aria-expanded='+str(opened).lower()
        yield 'KlikTombol',button(toggle)
        p.locator('#topbar').click(position={'x':345,'y':12})
        yield 'KlikTombol','Area kanan di luar sidebar diklik'
        expect(toggle.get_attribute('aria-expanded'),'false')
        expect(p.locator('#sidebar').evaluate("e=>e.classList.contains('show')"),False)
        yield 'PeriksaElemen','Menu tertutup dan aria-expanded=false'
    elif n==5:
        yield 'BukaHalaman',c.go('Registrasi')
        for f,v in [('username','qa_daftar'),('password',c.password),('confirm_password',c.password)]:
            yield 'IsiField',c.type(f,v)
        button(p.locator('form [type=submit]'))
        yes('Registrasi berhasil!' in p.locator('body').inner_text(),'Registrasi berhasil')
        yield 'KlikTombol','Konfirmasi registrasi tampil'
        yield 'PeriksaDatabase','role='+expect(registration(c,'qa_daftar'),'staff')
        yield 'MasukAkun',c.login('qa_daftar')
    elif n==6:
        c.go('Registrasi')
        req=p.context.request.post(c.base+'auth/register.php',form={'username':'qa_peran','password':c.password,
              'confirm_password':c.password,'role':'admin','csrf_token':c.field('csrf_token').input_value()})
        expect(req.status,200)
        yes('Registrasi berhasil!' in req.text(),'Akun uji berhasil didaftarkan')
        yield 'KirimRequestUji','Form registrasi dummy diproses, HTTP 200'
        yield 'PeriksaDatabase','role tersimpan='+expect(registration(c,'qa_peran'),'staff')
    elif n==7:
        req=p.goto(c.base+'scripts/create_admin.php')
        yield 'KirimRequestUji',current(c)
        expect((req.status,p.locator('form').count()),(403,0))
        yield 'PeriksaRespons','HTTP 403, jumlah form 0'
    elif n==8:
        env={**os.environ,'CLEANING_ADMIN_USER':'qa_cli','CLEANING_ADMIN_PASSWORD':c.password}
        def run():
            return subprocess.run(['php','-d','mysqli.default_port='+os.getenv('CLEANING_DB_PORT','3306'),
                                   ROOT/'cleaning/scripts/create_admin.php'],env=env,text=True,capture_output=True,timeout=10)
        r=run()
        expect(r.returncode,0)
        yes(c.password not in r.stdout+r.stderr,'Keluaran bebas password')
        yield 'JalankanCLI','Admin dibuat, exit 0'
        yield 'PeriksaDatabase','role='+expect(registration(c,'qa_cli'),'admin')
        r=run()
        yes(r.returncode==1 and 'sudah terdaftar' in r.stderr and c.password not in r.stdout+r.stderr,r.stderr.replace(c.password,'[disembunyikan]'))
        yield 'JalankanCLI','Nama duplikat ditolak, exit 1'
    elif n==9:
        yield 'MasukAkun',c.login('qa_staff')
        yield 'BukaHalaman',c.go('Registrasi')
        yield 'PeriksaHalaman',expect(current(c),'/cleaning/pages/dashboard.php')
    elif n==10:
        results=repeat()
        expect(len(results),30)
        expect(sum(x=='PASS' for x in results),30)
        yield 'JalankanKasus','TC-001 sampai TC-030 diputar ulang, 30 lulus. Lihat ulang-tc/kasus.csv.'

def pending(c,id):
    return c.scalar("""SELECT p.qty-COALESCE((SELECT SUM(t.qty) FROM transaksi t
        WHERE t.id_barang=p.id_barang AND t.jenis='masuk' AND
        (t.notes=CONCAT('REQ-',p.id_permintaan) OR t.notes LIKE CONCAT('REQ-',p.id_permintaan,' | %%'))),0)
        FROM permintaan p WHERE p.id_permintaan=%s""",(id,))

def stock(c,name):
    return c.scalar('SELECT stok_sekarang FROM barang WHERE nama_barang=%s',(name,))

def process(c,id):
    c.p.locator(f'button[data-id="{id}"][data-sisa]').click()
    modal=c.p.locator('#modalProsesMasuk')
    modal.wait_for(state='visible')
    expect(modal.locator('[name=id_permintaan]').input_value(),str(id))
    return f'Form penerimaan REQ-{id} terbuka'

def take_in(c):
    with c.p.expect_navigation(wait_until='load'):
        c.p.locator('#modalProsesMasuk [type=submit]').click()
    return 'Penerimaan dikirim'

def form_summary(c,page,label):
    val=c.p.locator('.summary-card').filter(has=c.p.locator('small',has_text=label)).locator('strong').inner_text()
    return int(val.replace(',','').replace('.',''))

def concurrent_out(c,bases):
    item=c.scalar("SELECT id_barang FROM barang WHERE nama_barang='Bersama Praktikum'")
    barrier=threading.Barrier(2,timeout=10)
    def submit(pair):
        base,user=pair
        with requests.Session() as s:
            s.trust_env=False
            login=s.post(base+'auth/login.php',data={'username':user,'password':c.password},allow_redirects=False,timeout=10)
            expect(login.status_code,302)
            form=s.get(base+'pages/transaksi_keluar.php',timeout=10)
            t=BeautifulSoup(form.text,'html.parser').select_one('#formKeluar [name=csrf_token]')['value']
            barrier.wait()
            r=s.post(base+'actions/transaksi_action.php',data={'action':'input_transaksi','jenis':'keluar',
                'id_barang':item,'qty':4,'tanggal':date.today().isoformat(),'notes':'Latihan paralel','csrf_token':t},
                allow_redirects=False,timeout=12)
            return r.status_code
    with ThreadPoolExecutor(2) as pool:
        return list(pool.map(submit,zip(bases,('qa_staff','qa_staff_b'))))

def findings(n,c,bases):
    p=c.p
    if n==1:
        before=c.scalar('SELECT COUNT(*) FROM transaksi')
        r=p.context.request.post(c.base+'actions/transaksi_action.php',max_redirects=0,
            form={'action':'input_transaksi','jenis':'masuk','id_barang':'1','qty':'1','tanggal':date.today().isoformat()})
        yield 'KirimRequestUji','Form transaksi dummy dikirim dari sesi tamu'
        expect([r.status,r.headers.get('location')],[302,'/cleaning/auth/login.php'])
        yield 'PeriksaRespons','302 menuju login'
        after=expect(c.scalar('SELECT COUNT(*) FROM transaksi'),before)
        yield 'PeriksaDatabase',f'{before} baris sebelum, {after} sesudah'
    elif n==2:
        yield 'MasukAkun',c.login('qa_staff')
        yield 'BukaHalaman',c.go('Kelola User',403)
        yes(p.locator('form').count()==0 and '403' in p.locator('body').inner_text() or
            'akses' in p.locator('body').inner_text().lower(),p.locator('body').inner_text())
        yield 'PeriksaRespons','403, isi halaman: '+p.locator('body').inner_text().strip()[:90]
    elif n==3:
        yield 'MasukAkun',c.login('qa_admin')
        yield 'BukaHalaman',c.go('Kelola Barang')
        for qty in (-1,5):
            p.locator('[data-bs-target="#modalTambah"]').click()
            modal=p.locator('#modalTambah')
            modal.wait_for(state='visible')
            modal.locator('[name=nama_barang]').fill('Cairan Praktikum')
            yield 'KlikTombol','Form tambah barang aktif, nama dummy diisi'
            modal.locator('[name=satuan]').select_option('liter')
            yield 'IsiField','Satuan liter'
            modal.locator('[name=stok_awal]').fill(str(qty))
            yield 'IsiField','Stok awal '+str(qty)
            button(modal.locator('[type=submit]'))
            yield 'KlikTombol','Form disubmit'
            rows=c.query("SELECT satuan,stok_sekarang FROM barang WHERE nama_barang='Cairan Praktikum'")
            expect(rows,[] if qty<0 else [('liter',5)])
            yield 'PeriksaDatabase','0 baris untuk stok negatif' if qty<0 else '1 barang, 5 liter'
            if qty<0 and modal.is_visible(): modal.locator('[data-bs-dismiss=modal]').first.click()
    elif n==4:
        expect(stock(c,'Bersama Praktikum'),5)
        yield 'SiapkanDataUji','Stok awal 5, dua akun Staff dan dua server PHP'
        expect(concurrent_out(c,bases),[302,302])
        yield 'KirimRequestUji','Dua sesi mengirim masing-masing 4 unit'
        hist=c.query("SELECT t.qty FROM transaksi t JOIN barang b USING(id_barang) WHERE b.nama_barang='Bersama Praktikum' AND jenis='keluar'")
        expect((stock(c,'Bersama Praktikum'),hist),(1,[(4,)]))
        yield 'PeriksaDatabase','Stok 1, satu transaksi keluar 4'
    elif n==5:
        expect([pending(c,1),pending(c,10)],[2,1])
        yield 'SiapkanDataUji','REQ-1 sisa 2 dan REQ-10 sisa 1 untuk barang Kifa'
        yield 'BukaHalaman',c.go('Barang Masuk')
        yield 'KlikTombol',process(c,1)
        yield 'IsiField',c.type('qty_masuk','1')
        yield 'KlikTombol',take_in(c)
        yield 'PeriksaDatabase','Sisa REQ-1 dan REQ-10 = '+str(expect([pending(c,1),pending(c,10)],[1,1]))
    elif n==6:
        names=['Baygon / HIT','Detergen/rinso','Kamper bola','Kapur Ajaib','Kifa']
        c.go('Stok Barang')
        stocks={r[1]:int(r[6]) for r in c.stock_rows()}
        c.go('Kelola Barang')
        for name in names:
            val=int(p.locator('tr.slide-in').filter(has=p.get_by_text(name,exact=True)).locator('.stock-indicator span').inner_text())
            expect(val,stocks[name])
            expect(val,stock(c,name))
        yield 'CekStokAntarHalaman',', '.join(f'{n} {stocks[n]}' for n in names)+' (dua halaman dan DB sama)'
    elif n==7:
        yield 'BukaHalaman',c.go('Kelola Barang')
        value=int(p.locator('tr.slide-in').filter(has=p.get_by_text('Detergen/rinso',exact=True)).locator('.stock-indicator span').inner_text())
        yield 'PeriksaData',f'Detergen/rinso = {value}'
        vals=c.query("""SELECT stok_awal,stok_sekarang,SUM(IF(jenis='masuk',qty,-qty)) FROM barang
            JOIN transaksi USING(id_barang) WHERE nama_barang='Detergen/rinso' GROUP BY id_barang""")[0]
        expect([int(x) for x in vals],[10,8,-2])
        expect(value,int(vals[0]+vals[2]))
        yield 'PeriksaDatabase','10 awal − 2 keluar = 8 tersimpan'
    elif n==8:
        yield 'BukaHalaman',c.go('Login')
        for w in (1840,375):
            yield 'UbahViewport',viewport(c,w)
            yield 'PeriksaElemen',title_box(c)
    elif n==9:
        yield 'BukaHalaman',c.go('Permintaan Barang')
        a=form_summary(c,'Permintaan Barang','Sisa Belum Masuk')
        yield 'PeriksaData',f'Sisa Belum Masuk = {a}'
        yield 'BukaHalaman',c.go('Barang Masuk')
        b=form_summary(c,'Barang Masuk','Total Qty Pending')
        yield 'PeriksaData',f'Total Qty Pending = {b}'
        val=sum(max(0,pending(c,r[0])) for r in c.query('SELECT id_permintaan FROM permintaan'))
        expect([a,b],[val,val])
        yield 'PeriksaDatabase',f'Sisa hasil perhitungan semua request = {val}'

def e2e(n,c,outdir):
    p=c.p
    if n==1:
        name='Terima Praktikum'
        expect(stock(c,name),10)
        yield 'SiapkanDataUji','Saldo awal 10'
        yield 'BukaHalaman',c.go('Permintaan Barang')
        yield 'PilihOpsi',c.item(name)
        yield 'IsiField',c.type('qty','5')
        button(c.field('qty').locator('xpath=ancestor::form').locator('[type=submit]'))
        ids=c.query("SELECT id_permintaan FROM permintaan JOIN barang USING(id_barang) WHERE nama_barang=%s AND qty=5",(name,))
        expect(len(ids),1)
        ident=ids[0][0]
        yield 'KlikTombol',f'Permintaan 5 tersimpan sebagai REQ-{ident}'
        yield 'BukaHalaman',c.go('Barang Masuk')
        yield 'KlikTombol',process(c,ident)
        yield 'IsiField',c.type('qty_masuk','3')
        yield 'KlikTombol',take_in(c)
        row=p.locator('tr').filter(has=p.locator('[data-label=Barang]',has_text=name))
        state=[row.locator(f'[data-label="{k}"]').inner_text().strip() for k in ('Sisa','Status')]
        expect(state,['2','Partial'])
        expect(stock(c,name),13)
        yield 'PeriksaData','Sisa 2, Partial, stok 13'
        c.menu('Barang Masuk')
        yield 'KlikTombol',process(c,ident)
        yield 'IsiField',c.type('qty_masuk','2')
        yield 'KlikTombol',take_in(c)
        row=p.locator('tr').filter(has=p.locator('[data-label=Barang]',has_text=name))
        expect([row.locator(f'[data-label="{k}"]').inner_text().strip() for k in ('Sisa','Status')],['0','Complete'])
        expect([stock(c,name),pending(c,ident)],[15,0])
        yield 'PeriksaDatabase','Stok DB 15, sisa DB 0, halaman menampilkan Complete'
    if n==2:
        name='Keluar Praktikum'
        expect(stock(c,name),10)
        yield 'SiapkanDataUji','Saldo awal 10'
        yield 'BukaHalaman',c.go('Barang Keluar')
        yield 'PilihOpsi',c.item(name)
        yield 'IsiField',c.type('qty','3')
        with p.expect_navigation(wait_until='load'):
            button(p.locator('#formKeluar [type=submit]'))
        yield 'KlikTombol','Transaksi dikirim'
        hist=c.query("SELECT qty FROM transaksi JOIN barang USING(id_barang) WHERE nama_barang=%s AND jenis='keluar'",(name,))
        expect((stock(c,name),hist),(7,[(3,)]))
        yield 'PeriksaDatabase','Saldo 7, satu transaksi keluar 3 unit'
    if n==3:
        yield 'BukaHalaman',c.go('Laporan Bulanan')
        day=date.today()
        for key,value in [('bulan',str(day.month)),('tahun',str(day.year)),('kategori','')]:
            c.field(key).select_option(value)
        yield 'PilihOpsi',f'{day:%Y-%m}, semua kategori'
        yield 'KlikTombol',button(p.locator('#filterForm [type=submit]'))
        def quantities(cells,cols):
            return [int(cells[i].replace(',','').replace('-','0')) for i in cols]
        ui_rows=p.locator('tr[data-nama]').evaluate_all("(rs)=>rs.map(r=>Array.from(r.cells,c=>c.innerText.trim()))")
        names=p.locator('tr[data-nama]').evaluate_all("rs=>rs.map(r=>r.dataset.nama)")
        ui={name:quantities(r,(4,5,7,9,11)) for name,r in zip(names,ui_rows,strict=True)}
        ledger={}
        for id,name,opening,balance in c.query('SELECT id_barang,nama_barang,stok_awal,stok_sekarang FROM barang'):
            req=c.scalar('SELECT COALESCE(SUM(qty),0) FROM permintaan WHERE id_barang=%s',(id,))
            ins,outs=c.query("SELECT COALESCE(SUM(IF(jenis='masuk',qty,0)),0), COALESCE(SUM(IF(jenis='keluar',qty,0)),0) FROM transaksi WHERE id_barang=%s",(id,))[0]
            if any(int(z)>0 for z in (opening,req,ins,outs)):
                ledger[name.lower()]=list(map(int,[opening,req,ins,outs,balance]))
        expect(ui,ledger)
        yield 'PeriksaData',f'{len(ui)} barang, lima kolom kuantitas cocok dengan data transaksi'
        with p.expect_download() as dl:
            button(p.get_by_text('Export Excel',exact=True))
        d=dl.value
        path=outdir/'ekspor-laporan.xls'
        d.save_as(path)
        yield 'KlikTombol','Lampiran diunduh: '+d.suggested_filename
        parsed=BeautifulSoup(path.read_bytes(),'html.parser')
        yes(parsed.select_one('table') is not None and bool(parsed.select('th')),'Tabel ekspor terbaca')
        yield 'PeriksaElemen',f'Tabel HTML dalam lampiran .xls, {path.stat().st_size} byte'
        export={}
        for row in parsed.select('tr'):
            cells=[td.get_text(strip=True) for td in row.select('td')]
            if len(cells)==14: export[cells[2].lower()]=quantities(cells,(5,6,8,10,12))
        expect(export,ui)
        yield 'PeriksaData',f'{len(export)} baris ekspor cocok dengan layar dan basis data'
    if n==4:
        c.login('qa_staff')
        p.locator('#sidebar a[href$="logout.php"]').click()
        yes('logout' in p.locator('body').inner_text().lower(),'Pesan logout tersedia')
        yield 'KeluarAkun',current(c)
        yield 'BukaHalaman',c.go('Dashboard')
        yield 'PeriksaHalaman',expect(current(c),'/cleaning/auth/login.php')

def filters(n,c):
    label={1:'menipis',2:'cukup',3:'habis'}[n]
    yield 'BukaHalaman',c.go('Stok Barang')
    pill=c.p.locator('.status-pill-'+label)
    before=int(pill.locator('.badge').inner_text())
    yes(before>0,'Prasyarat contoh '+label)
    yield 'PeriksaData',f'Ringkasan awal {label} = {before}'
    yield 'KlikTombol',button(pill)
    rows=c.stock_rows()
    expect(len(rows),before)
    for r in rows:
        v=int(r[6])
        yes(r[8].lower().startswith(label) and {'menipis':1<=v<=4,'cukup':v>4,'habis':v==0}[label],str(r))
    return_value=', '.join(str(r[6]) for r in rows)
    yield 'PeriksaData',f'{len(rows)} baris {label}, stok {return_value}'
