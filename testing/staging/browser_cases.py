"""Adapter untuk 30 kasus fungsional pada lembar keyword kelompok."""
from urllib.parse import urlparse, parse_qs

PAGES={'Login':'auth/login','Registrasi':'auth/register','Dashboard':'pages/dashboard',
       'Stok Barang':'pages/stok','Permintaan Barang':'pages/permintaan','Barang Masuk':'pages/transaksi_masuk',
       'Barang Keluar':'pages/transaksi_keluar','Kelola Barang':'pages/barang','Laporan Bulanan':'pages/laporan_bulanan',
       'Kelola User':'pages/users'}

def expect(value, expected):
    if value != expected:
        raise AssertionError(f'aktual {value!r}, harapan {expected!r}')
    return value

def yes(value, description):
    if not value: raise AssertionError(description)
    return description

class Case:
    def __init__(self, page, base, db, password):
        self.p=page
        self.base=base
        self.db=db
        self.password=password
        self.mem={}

    def query(self, sql, args=()):
        with self.db.cursor() as c:
            c.execute(sql,args)
            return list(c.fetchall())

    def scalar(self, sql, args=()):
        return self.query(sql,args)[0][0]

    def go(self,name, status=200):
        res=self.p.goto(self.base+PAGES[name]+'.php',wait_until='load')
        return f'{urlparse(self.p.url).path} (HTTP {expect(res.status,status)})'

    def field(self,name):
        return self.p.locator(f'[name="{name}"]').first

    def type(self,name,value):
        inp=self.field(name)
        inp.fill(value)
        expect(inp.input_value(),value)
        return name+' terisi' if value else name+' kosong'

    def login(self,user):
        self.go('Login')
        self.type('username',user)
        self.type('password',self.password)
        self.p.locator('[name=login]').click()
        self.p.wait_for_url('**/pages/dashboard.php')
        return f'{user} masuk ke {urlparse(self.p.url).path}'

    def menu(self,name):
        link=self.p.locator(f'nav a[href="/cleaning/{PAGES[name]}.php"]')
        expect(link.inner_text().strip(),name)
        link.click()
        expect(urlparse(self.p.url).path,'/cleaning/'+PAGES[name]+'.php')
        return name+' terbuka lewat menu'

    def item(self,label):
        value='' if not label else str(self.scalar('SELECT id_barang FROM barang WHERE nama_barang=%s',(label,)))
        control=self.field('id_barang')
        control.select_option(value)
        expect(control.input_value(),value)
        return f'{label or "(kosong)"}, opsi {value or "kosong"}'

    def stock_rows(self):
        return self.p.locator('table tbody tr').evaluate_all(
            "(rs)=>rs.map(r=>Array.from(r.cells,c=>c.innerText.trim())).filter(r=>r.length===9)")
    def validity(self,field,values,expected):
        el=self.field(field)
        results=[]
        for v in values:
            if field=='id_barang': self.item(v)
            else: el.fill(v)
            results.append(el.evaluate('e=>e.checkValidity()'))
        expect(results,expected)
        return ', '.join(f'{v or "kosong"}={"valid" if b else "ditolak"}' for v,b in zip(values,results))

    def form(self,page):
        form=self.field('qty').locator('xpath=ancestor::form')
        conditions=form.evaluate("""f=>({
            barang:!!f.querySelector('select[name=id_barang][required]'),
            jumlah:!!f.querySelector('input[name=qty][type=number][min="1"][required]'),
            tanggal:!!f.querySelector('input[name=tanggal][type=date][required]'),
            keterangan:!!f.querySelector('textarea:not([required])'),
            kirim:!!f.querySelector('button[type=submit]:not([disabled])')
        })""")
        yes(all(conditions.values()),str(conditions))
        expect(self.p.locator('.page-title').inner_text(),page)
        if page=='Barang Keluar':
            yes(self.p.locator('nav').count()>=2 and self.p.locator('table').count()>0,'Navigasi dan tabel tersedia')
        return ', '.join(conditions)+' tersedia'

    def setup_tc(self,n):
        if n in (3,4,5,6): self.go('Login')
        if n in (8,13): self.go('Dashboard')
        if n in (9,10,11,12): self.go('Stok Barang')
        if 14<=n<=18: self.go('Permintaan Barang')
        if n==19: self.go('Barang Masuk')
        if n>=20: self.go('Barang Keluar')

    def tc_step(self,n,k,arg):
        v=arg.split('; ')
        p=self.p
        if k=='BukaHalaman':
            return self.menu(arg) if n==13 else self.go(arg)
        if k=='MasukAkun': return self.login('qa_staff')
        if k=='IsiField':
            if v[0]=='Nama Barang':
                desc=self.type('nama',v[1])
                p.wait_for_url(lambda u: parse_qs(urlparse(u).query).get('nama')==[v[1]],wait_until='load')
                return desc
            return self.type(v[0],'' if v[1]=='KOSONG' else ('qa_tidak_terdaftar' if v[0]=='username' else 'latihan_salah'))
        if k=='PilihOpsi':
            if v[0]=='Kategori':
                key='' if v[1]=='Semua Kategori' else v[1].lower()
                self.field('kategori').select_option(key)
                p.wait_for_url(lambda u:parse_qs(urlparse(u).query,keep_blank_values=True).get('kategori')==[key],wait_until='load')
                expect(self.field('kategori').input_value(),key)
                return 'Kategori '+v[1]
            return self.item('' if v[1]=='KOSONG' else v[1])
        if k=='KlikTombol':
            if arg=='Login': p.locator('[name=login]').click()
            elif arg=='Filter':
                with p.expect_navigation(wait_until='load'):
                    p.locator('#filterForm [type=submit]').click()
            elif arg=='Reset': p.get_by_role('link',name='Reset').click()
            else: raise ValueError(arg)
            return arg+' diklik, halaman '+urlparse(p.url).path
        if k=='PeriksaPesan':
            return yes('Username tidak ditemukan!' in p.locator('body').inner_text(),'Pesan “Username tidak ditemukan!” tampil')
        if k=='PeriksaHalaman':
            path=expect(urlparse(p.url).path,'/cleaning/'+PAGES[v[0]]+'.php')
            if n==6: expect(p.locator('nav[aria-label="Menu utama"]').count(),0)
            return path
        if k=='PeriksaData':
            rows=self.stock_rows()
            if n==11 and 'kosong' in arg:
                expect(len(rows),0)
                return yes('Tidak ada barang ditemukan' in p.locator('body').inner_text(),'0 hasil, pesan data kosong tampil')
            sql='SELECT nama_barang FROM barang'
            if n==10 and 'saja' in arg: names=self.query(sql+' WHERE kategori=%s',(v[1].split()[0].lower(),))
            elif n==11: names=self.query(sql+' WHERE nama_barang LIKE %s',('%Sabun%',))
            else: names=self.query(sql)
            expect(sorted(x[1] for x in rows),sorted(x[0] for x in names))
            return f'{len(rows)} nama cocok dengan database, kategori '+', '.join(sorted({x[2] for x in rows}))
        if k=='CekTampilan':
            if n in (14,20): return self.form('Permintaan Barang' if n==14 else 'Barang Keluar')
            if n==9:
                expect(p.locator('.page-title').inner_text(),'Stok Barang')
                return yes(bool(self.stock_rows()),'Tabel stok berisi data barang')
            heads=p.locator('table').evaluate_all("(ts)=>ts.map(t=>t.tHead ? Array.from(t.tHead.rows[0].cells,c=>c.innerText.trim()):[])")
            yes(any('Sisa' in h and 'Diminta' in h for h in heads) and any('Qty' in h and 'Dari' in h for h in heads),'Header kedua tabel barang masuk')
            yes(p.locator('nav').count()>0 and p.locator('.page-title').inner_text()=='Barang Masuk','Judul dan menu tersedia')
            return str([h for h in heads if h])
        if k=='PeriksaElemen':
            if n==1:
                for sel in ['h1','form','#username','#password','[name=login]']: expect(p.locator(sel).first.is_visible(),True)
                return 'Judul, form, username, password dan tombol login terlihat'
            if n==2:
                f=p.locator('form')
                expect(f.count(),1)
                vals=f.evaluate("f=>[f.method,new URL(f.action).pathname,!!f.querySelector('#username'),!!f.querySelector('#password'),!!f.querySelector('[name=login]')]")
                expect(vals,['post','/cleaning/auth/login.php',True,True,True])
                return str(vals)
            if n==8:
                expect(p.locator('.page-title').inner_text(),'Dashboard')
                for name in ['Stok Barang','Permintaan Barang','Barang Masuk','Barang Keluar']:
                    yes(p.locator(f'nav a[href="/cleaning/{PAGES[name]}.php"]').is_visible(),name)
                yes('Ringkasan Sistem' in p.locator('body').inner_text(),'Ringkasan')
                heads=p.locator('table thead').all_inner_texts()
                yes(any('Stok' in h for h in heads) and any('Jenis' in h and 'Qty' in h for h in heads),'Tabel stok dan transaksi')
                return 'Empat menu, ringkasan, tabel stok dan transaksi terakhir terlihat'
            if n==12:
                expect([self.field(f).input_value() for f in ('nama','kategori')],['',''])
                return 'Nama kosong, kategori kembali ke Semua'
            if n==21: return self.form('Barang Keluar')
            exp=None if 'awal' in arg or 'kosong' in arg else ('2' if 'max 2' in arg else '35')
            return 'max='+str(expect(self.field('qty').get_attribute('max'),exp))
        if k=='PeriksaValiditas':
            if n<=5:
                states=[self.field(f).evaluate('e=>e.checkValidity()') for f in ('username','password')]
                expect(states, {3:[False,False],4:[False,True],5:[True,False]}[n])
                expect(p.locator('form').evaluate('e=>e.checkValidity()'),False)
                return 'username, password = '+str(states)+', form ditolak'
            if n in (15,22): return self.validity('qty',['','0','-1']+(['10'] if n==15 else ['1','2']),[False]*3+[True]*(1 if n==15 else 2))
            if n in (16,23): return self.validity('id_barang',['','Baygon / HIT'],[False,True])
            if n in (17,24): return self.validity('tanggal',['','2026-11-23'],[False,True])
            if n in (18,25): return self.validity('keterangan' if n==18 else 'notes',['', 'catatan kebutuhan operasional' if n==18 else 'Pemakaian barang untuk cleaning lobby'],[True,True])
            return self.validity('qty',['3','2'],[False,True]) if '3,2' in arg else self.validity('qty',['3'],[True])
        if k=='CekBatasStok':
            name,limit=v[0],int(v[1])
            self.item(name)
            expect(self.field('qty').get_attribute('max'),str(limit))
            return self.validity('qty',[str(limit+i) for i in (-1,0,1)],[True,True,False])
        raise ValueError(f'Keyword tanpa adapter untuk TC-{n:03}: {k}')
