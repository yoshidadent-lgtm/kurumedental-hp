#!/usr/bin/env python3
"""プライバシーポリシーのページ（privacy/index.html）を作る。文面は、このファイルの SECTIONS を書き換える。
下書き：理事会などで確認してから、公開する。［　］の部分は、公開前に埋める。"""
import json, pathlib, html, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
site = json.loads((ROOT / 'data/site.json').read_text(encoding='utf-8'))
P = '../'
THEME = P + 'wp-content/themes/spacious-child'
import hashlib
ver = lambda f: hashlib.md5((ROOT / 'wp-content/themes/spacious-child/css' / f).read_bytes()).hexdigest()[:8]
frag = lambda n: (ROOT / 'templates' / n).read_text(encoding='utf-8').replace('{{R}}', P).replace('{{T}}', THEME).replace('{{YEAR}}', str(datetime.date.today().year))
robots = '<meta name="robots" content="noindex, nofollow">\n' if site.get('preview') else ''

ORG = '一般社団法人久留米歯科医師会'
SECTIONS = [
 ('基本方針', [
  f'{ORG}（以下「当会」）は、会員の皆さまと、本サイト（当会のホームページ）をご利用くださる皆さまの個人情報を、大切に取り扱います。個人情報の保護に関する法律をはじめ、関係する法令を守り、次の方針に従って、取り扱います。',
  '当会は、公益社団法人福岡県歯科医師会の会員団体です。個人情報の取り扱いについては、福岡県歯科医師会の「個人情報保護方針」に準じて、行います。']),
 ('会員の個人情報の利用目的', [
  '当会は、会員の個人情報（お名前、医院の名称・住所・電話番号、診療や健診の受付状況など）を、次の目的のために利用します。',
  '１．地域の皆さまへの案内のため、本サイトの「地域の歯医者さん」「休日診療のご案内」「健診事業のご案内」などに、医院の情報を掲載すること。',
  '２．会員名簿の作成・配布。',
  '３．各種のご連絡、機関誌などの発送。',
  '４．会員の福利厚生のための、慶弔見舞制度などの運営。',
  '５．会費の徴収・管理。',
  '６．当会の目的に関する事業を、行うこと。',
  'これらの目的の範囲を超えて、利用することは、ありません。目的を変更するときは、あらかじめ、本サイトなどでお知らせします。']),
 ('個人情報の取得について', [
  '会員の個人情報は、入会申込書、会員票、変更の届出などにより、ご本人から、取得します。',
  '本サイトには、お名前・ご住所・メールアドレスなどの個人情報を入力していただくフォームは、ありません。会員の方だけが見られるページも、ありません。',
  '電話・郵送・ご来会などで、お問い合わせをいただいた場合に、お名前・ご連絡先などを、おうかがいすることがあります。その情報は、お問い合わせへの対応のためにだけ、使います。']),
 ('個人情報の第三者への提供について', [
  '当会は、次の場合を除き、ご本人の同意なく、個人情報を第三者に提供しません。',
  '・上の利用目的のために、必要な範囲で、会費の徴収・管理などの業務を、外部に委託する場合（委託先を、適切に監督します）。',
  '・法令に基づく場合。']),
 ('個人情報の管理について', [
  '当会は、個人情報を、正確で最新の内容に保つよう努めます。また、漏えい、滅失、き損、不正な利用を防ぐために、必要で適切な管理を行います。']),
 ('開示・訂正・削除などのご請求について', [
  '当会が保有する、ご本人の個人情報について、開示・訂正・追加・削除・利用の停止などのご請求があった場合は、ご本人であることを確認したうえで、法令に従って、速やかに対応します。「お問い合わせ窓口」に、ご連絡ください。']),
 ('本サイトの利用について（アクセス情報・外部サービス）', [
  '本サイトでは、アクセス解析のサービスや、広告の仕組みは、使っていません。',
  '本サイトを運営する、サーバーの管理のため、当会は、アクセスの記録（アクセスした日時、IPアドレス、閲覧したページ、ブラウザの種類など）を、取得し、保存します。この記録は、障害への対応と、不正なアクセスの防止のためにだけ使い、個人を特定するためには使いません。必要な期間が過ぎた記録は、削除します。',
  '「案内地図」と「歯科助手講習会のご案内」のページには、Google LLC の「Googleマップ」を、埋め込んで表示しています。このとき、Googleに、ご利用の端末の情報が送られる場合があります。その取り扱いは、Googleのプライバシーポリシーに従います。']),
 ('リンク・著作権・免責について', [
  '本サイトには、ほかの団体などのサイトへのリンクがあります。リンク先での、個人情報の取り扱いや、掲載内容については、当会は、責任を負いません。',
  '本サイトの文章・写真・イラストなどの著作権は、当会または、それぞれの権利者に属します。法令で認められる場合を除き、無断で、転載・複製・改変することは、できません。',
  '本サイトの内容は、できるだけ正確なものを掲載するよう努めていますが、その正確さや、最新であることを、保証するものではありません。診療や健診の最新の情報は、お電話などでも、ご確認ください。']),
 ('このポリシーの見直しについて', [
  '当会は、法令の改正や、本サイトの変更に合わせて、このポリシーを、見直すことがあります。変更した場合は、本サイトに掲載した時点から、効力を生じます。',
  '制定日：2026年11月24日']),
]
CONTACT = (f'{ORG}', '〒830-0013 福岡県久留米市櫛原町98', '0942-32-7063', '0942-32-7071')

def para(t):
    return '<p>%s</p>' % html.escape(t)
body = ''
for i, (h, ps) in enumerate(SECTIONS, 1):
    body += f'<section class="pp-card">\n<h2 class="pp-h"><span class="pp-no">{i}</span>{html.escape(h)}</h2>\n<div class="pp-body">' + ''.join(para(p) for p in ps) + '</div>\n</section>\n'
contact = (f'<section class="pp-card pp-contact">\n<h2 class="pp-h"><span class="pp-no">{len(SECTIONS)+1}</span>お問い合わせ窓口</h2>\n<div class="pp-body">'
           f'<p><strong>{html.escape(CONTACT[0])}</strong><br>{html.escape(CONTACT[1])}<br>TEL <a href="tel:{CONTACT[2].replace("-", "")}">{CONTACT[2]}</a>　FAX {CONTACT[3]}</p></div>\n</section>\n')

page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(site['title'])}</title>
<meta name="description" content="久留米歯科医師会のホームページの、プライバシーポリシーです。">
<link rel="canonical" href="{site['origin']}/privacy/">
{robots}<link rel="icon" href="{P}favicon.ico" sizes="48x48">
<link rel="icon" href="{P}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{P}apple-touch-icon.png">
<link rel="stylesheet" href="{THEME}/css/chrome.css?v={ver('chrome.css')}">
<link rel="stylesheet" href="{THEME}/css/policy.css?v={ver('policy.css')}">
</head>
<body>
{frag('chrome_header.html')}

<main id="main" class="pp-main">
  <div class="wrap pp-wrap">
    <h1 class="pp-title">プライバシーポリシー<small>Privacy Policy</small></h1>
    <p class="pp-lead">当会のホームページを、安心してご利用いただくための、個人情報の取り扱いの方針です。</p>
{body}{contact}    <p class="pp-back"><a class="pp-btn" href="{P}">トップページへ戻る</a></p>
  </div>
</main>

{frag('chrome_footer.html')}
</body>
</html>
'''
(ROOT / 'privacy').mkdir(exist_ok=True)
(ROOT / 'privacy/index.html').write_text(page, encoding='utf-8')
print('作成: privacy/index.html（プライバシーポリシー）')
