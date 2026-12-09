# voegt ronde 9-dec-avond toe aan kennis_full.json -> kennis_full2.json
import json
k=json.load(open('/tmp/app/kennis_full.json'))
def it(n,links,g='',x=None):
    d={'n':n,'g':g,'k':[{'l':l,'u':u} for l,u in links]}
    if x:d['x']=x
    return d
add={
 'Sika (Sikafloor)':[
  it('Ucrete MF (cement-PU, 4–6 mm)',[('TM-blad','https://bel.sika.com/dms/getdocument.get/83122e6d-ffd6-4baa-90dd-10848f7c1e47/sika-ucrete-mf.pdf'),('Brochure Ucrete NL','https://bel.sika.com/dam/dms/be01/l/Brochure-Sika-Ucrete-Industrial-Flooring-NL-lowres.pdf')],'cement-PU',x='VIB-blad via Sika opvragen'),
  it('Ucrete UD 200 (cement-PU, 6–12 mm)',[('TM-blad','https://bel.sika.com/dms/getdocument.get/b85609bc-154f-4c9a-b221-06491c618aa4/sika-ucrete-ud-200.pdf')],'cement-PU',x='VIB-blad via Sika opvragen'),
  it('Ucrete TZ (terrazzo)',[('TM-blad','https://nld.sika.com/dms/getdocument.get/70049c3e-1b33-40fd-bed8-d47c0736b312/sika-ucrete-tz.pdf')],'cement-PU'),
  it('Sikafloor-21 PurCem (cement-PU)',[('TM-blad','https://kornuyt.nl/storage/sikafloor-21-purcem-p1Bm.pdf'),('Brochure PurCem','https://bel.sika.com/content/dam/dms/be01/c/Brochure_Flooring_Sikafloor-PurCem_BE-nl.pdf')],'cement-PU'),
  it('Sikafloor-22 PurCem',[('TM-blad','https://bel.sika.com/dam/dms/be01/2/tds-sikafloor-22-purcem-nl.pdf')],'cement-PU'),
  it('Sikafloor-2540 W (watergedragen epoxy rolcoating)',[('TM-blad','https://nld.sika.com/dam/dms/nl01/j/sikafloor_-2540_w.pdf'),('VIB A','https://nld.sika.com/dam/dms/nl01/7/sds-sikafloor-2540wparta.pdf'),('DoP','https://bel.sika.com/content/dam/dms/be01/b/DoP_Sikafloor_2540W_nl.pdf')],'rolcoating'),
  it('Sikafloor ProSeal W (stofbinder / sealer)',[('TM-blad','https://nld.sika.com/content/dam/dms/nl01/3/sikafloor_prosealw.pdf')],'stofbinder'),
  it('Sikafloor Level-30 (zware egaline, C40)',[('TM-blad','https://nld.sika.com/content/dam/dms/nl01/r/sikafloor-level-30.pdf')],'egaline'),
  it('Sikafloor-300 Level',[('TM-blad','https://bel.sika.com/dam/dms/be01/v/sikafloor_-300_level.pdf')],'egaline'),
  it('Sikafloor-200 Level',[('TM-blad','https://bel.sika.com/content/dam/dms/be01/s/sikafloor_-200_level.pdf')],'egaline'),
  it('Egalisatiemortelwijzer (alle Sika-egalines)',[('Wijzer','https://bel.sika.com/dam/dms/be01/Sika-egalisatiemortelwijzer-nl-2021.pdf')],'egaline'),
 ],
 'Flowcrete (Tremco CPG)':[it('Flowfresh MF (cement-PU, 4–6 mm)',[('Systeemblad','https://www.flowcrete.eu/media/26801/fc_sbu_flowfresh_mf_nl_20221107.pdf'),('TM-blad','https://www.flowcrete.eu/media/27557/fc_tds_flowfresh_mf_nl_20221207.pdf')],'cement-PU')],
 'Mapei (Mapefloor)':[it('Mapefloor CPU/MF (cement-PU, 3–6 mm)',[('TM-blad','https://cdn.shopify.com/s/files/1/0015/5369/4792/files/TDS_Mapefloor_CPU-MF.pdf')],'cement-PU'),
   it('Mapefloor I 500 W (watergedragen epoxy)',[('TM-blad','https://cdn.shopify.com/s/files/1/0321/5320/6920/files/mapefloor_500_w_data_sheet.pdf')],'gietvloer'),
   it('Mapecoat I 600 W (primer)',[('Productpagina','https://mapei.com/za/en/products-and-solutions/products/detail/mapecoat-i-600w')],'primer')],
 'Remmers':[it('Crete SL 80 (cement-PU, binnen)',[('TM-blad','https://media.remmers.com/celum/export/documents/TM_226863_nl_NL_109264.pdf')],'cement-PU')],
 'Nelf / Nylo':[it('Nylo Floorcoat RC (epoxy rolcoating)',[('TM-blad','https://res.cloudinary.com/nelf/image/upload/v1688560941/TM%20bladen/TM%20Nylo/1125_nl_nylo_floorcoat_rc.pdf')],'rolcoating'),
   it('Nylo EP Primer WV',[('TM-blad','https://res.cloudinary.com/nelf/image/upload/v1624351172/TM%20bladen/TM%20Nylo/649_nl_nylo_ep_primer_wv.pdf')],'primer'),
   it('Nylo Topcoat PU/WV Satin',[('TM-blad','https://res.cloudinary.com/nelf/image/upload/v1690264324/TM%20bladen/TM%20Nylo/573_nl_nylo_topcoat_pu_wv_satin.pdf')],'aflak')],
 'Einza':[it('LawiPur BW (2K PU watergedragen, binnen en buiten)',[('TM-blad','https://www.einza.com/fileadmin/datasheets/technical/einzA_LawiPur_BW_TM_NL.pdf')],'rolcoating'),
   it('LawiPen 2K-PU Siegel',[('TM-blad','https://www.einza.com/fileadmin/datasheets/technical/einzA_LawiPen_2-K-PU-Siegel_TM_NL.pdf')],'aflak'),
   it('LawiDur 2K-PU Klarlack (buiten)',[('TM-blad','https://www.einza.com/fileadmin/datasheets/technical/einzA_LawiDur_2-K-PU-Klarlack_TM_EN.pdf')],'aflak'),
   it('Markeringsverf (belijning, acryl)',[('TM-blad','https://www.einza.com/fileadmin/datasheets/technical/einzA_Markierungsfarbe_TM_NL.pdf')],'belijning'),
   it('Overzicht vloercoatings',[('Brochure','https://www.einza.com/fileadmin/einzA_Bodenbeschichtungen_DT_2020.pdf')],'')],
 'StoCretec':[it('StoPma TC 500 (PMMA markering buiten)',[('TM-blad','https://www.sto.de/webdocs/productdocuments/TechnicalDataSheet_StoPma_TC_500_0101_DE_06_00.PDF')],'belijning')],
 'Triflex':[it('Triflex Cryl Finish 205 (PMMA)',[('TM-blad','https://www.heinze.de/m2/49/65549/etc/37/48630137.pdf')],'belijning'),
   it('Triflex Cryl SC 237 (markering)',[('TM-blad','https://www.heinze.de/m2/49/65549/etc/43/48630143.pdf')],'belijning')],
 'SOPREMA (ALSAN PMMA)':[it('ALSAN 975 FT (transparante sealer)',[('TM-blad','https://lotus.soprema.fr/www/reftechsop.nsf/($AllByUNID)/D2C588FDEF3C9FD2C12585050031CC35/$File/BETF-WPLEU0036.b-NL%20ALSAN%20975%20FT.pdf')],'aflak')],
 'Egaline (BMN-assortiment)':[
  it('CEBO Egaline 2–20 mm (CT-C25-F5)',[('TM-blad','https://media.bmn.nl/image/upload/prod/5/a/3/7/5a37fe06faf2435989a4a84d497880f07b8fd8ac_CEBO_Productblad_Egaline_Rev_08_12_2022'),('VIB-blad','https://www.bmn.nl/media/akeneo_connector/media_files/C/E/CEBO_Veiligheidsblad_Egaline_v1_2_1__f593.pdf'),('DoP','https://www.bmn.nl/media/akeneo_connector/asset_files/f/4/f4b3bcd5d50db2aab7fc32f63c7ef6b43ba1c966_DoP_CEBO_EGALINE_CT_C25_F5_25_v1_3_1__2639.pdf')],'cement'),
  it('CEBO Egaline FIJN (CT-C25-F6)',[('TM-blad','https://www.bmn.nl/media/akeneo_connector/asset_files/2/0/20231208_CEBO_Egaline_FIJN_Productblad_07f9.pdf'),('VIB-blad','https://www.bmn.nl/media/akeneo_connector/asset_files/2/0/20231206_CEBO_Egaline_FIJN_Veiligheidsblad_477d.PDF')],'cement'),
  it('Coba CLM400 (cementvloeren)',[('Productpagina BMN','https://www.bmn.nl/coba-clm400-egalisatiemortel-cementvloeren-25kg-grijs')],'cement',x='TM-blad niet gevonden'),
  it('Coba ALM500 (calciumsulfaat)',[('TM-blad','https://www.bmn.nl/media/akeneo_connector/media_files/2/1/212_ALM500_fe63.pdf')],'gips'),
  it('weberfloor fiber 4–30 mm',[('TM-blad','https://www.nl.weber/files/nl/2021-04/weberfloor_fiber-NL-PIB.pdf'),('Productpagina BMN','https://www.bmn.nl/weber-floor-fiber-vezelversterkte-egalisatie-4-30mm-25kg')],'cement'),
  it('ARDEX K 80 (5–50 mm)',[('TM-blad','https://www.ardex.eu/fileadmin/globalPimFiles/2026/Context/smart/TDS/NL/ARDEX_K_80_TDS_BE-NL_2026-08-19.pdf'),('VIB-blad','https://media.bmn.nl/image/upload/prod/6/9/6/b/696bb11f5deb00e5acb0cc3f85d33dba1b9129fa_ARDEX_K_80_SDS_AXD_2.1_nl')],'cement'),
  it('ARDEX K 301 buitenegalisatie',[('TM-blad (EN)','https://www.buildsite.com/pdf/ardex/ARDEX-K-301-Product-Data-2910885.pdf'),('Productpagina BMN','https://www.bmn.nl/ardex-k301-buitenegalisatie-25kg')],'cement, buiten'),
 ],
}
for b,items in add.items():
    k.setdefault(b,[])
    names={i['n'] for i in k[b]}
    k[b]+= [i for i in items if i['n'] not in names]
json.dump(k,open('/tmp/app/kennis_full2.json','w'),ensure_ascii=False)
print(sum(len(v) for v in k.values()))
