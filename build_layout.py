"""Render held-out crop parcel maps with QGIS; expects qgis/heldout_predictions.gpkg."""
import os
from pathlib import Path
mac=Path('/Applications/QGIS.app/Contents/Resources/qgis')
if mac.is_dir(): os.environ.setdefault('PROJ_DATA',str(mac/'proj'))
from qgis.core import *
from qgis.PyQt.QtGui import QColor,QFont
from qgis.PyQt.QtCore import Qt
out=Path(__file__).resolve().parent/'qgis'
app=QgsApplication([],False)
if mac.is_dir(): app.setPrefixPath(str(mac),True)
app.initQgis();p=QgsProject.instance()
crs=QgsCoordinateReferenceSystem('EPSG:32632');p.setCrs(crs)
palette={'barley':'#b9a45a','grassland':'#45a36f','maize':'#d5b33e','onion':'#b75b98','potato':'#9a784c','sugar_beet':'#5296c0','wheat':'#e08b40'}
def symbol(c): return QgsFillSymbol.createSimple({'color':c,'outline_style':'no'})
def layer(title,field,colors):
    l=QgsVectorLayer(str(out/'heldout_predictions.gpkg')+'|layername=heldout',title,'ogr')
    assert l.isValid() and l.featureCount()==3535
    l.setRenderer(QgsCategorizedSymbolRenderer(field,[QgsRendererCategory(k,symbol(v),str(k)) for k,v in colors.items()]))
    p.addMapLayer(l);p.layerTreeRoot().findLayer(l.id()).setItemVisibilityChecked(False);return l
layers=[layer('Registered crop','crop_group',palette),layer('Predicted crop','predicted',palette),layer('Disagreement','correct',{0:'#c63432',1:'#abbab7'})]
extent=QgsRectangle(layers[0].extent());extent.scale(1.08)
p.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(extent,crs))
p.layerTreeRoot().findLayer(layers[1].id()).setItemVisibilityChecked(True)
layout=QgsPrintLayout(p);layout.initializeDefaults();layout.setName('Groningen spatial holdout');layout.pageCollection().pages()[0].setPageSize('A3',QgsLayoutItemPage.Landscape)
def place(it,x,y,w,h):
    layout.addLayoutItem(it);it.attemptMove(QgsLayoutPoint(x,y));it.attemptResize(QgsLayoutSize(w,h));return it
def label(s,x,y,w,h,size=11,bold=False):
    it=QgsLayoutItemLabel(layout);it.setText(s);it.setMargin(0);f=QFont('Helvetica Neue');f.setPointSizeF(size);f.setBold(bold);it.setFont(f);it.setFontColor(QColor('#173b40'));it.setVAlign(Qt.AlignVCenter);return place(it,x,y,w,h)
def box(x,y,w,h,c):
    it=QgsLayoutItemShape(layout);it.setShapeType(QgsLayoutItemShape.Rectangle);it.setSymbol(symbol(c));return place(it,x,y,w,h)
label('AlphaEarth crop classification | Groningen, Netherlands',10,8,400,14,22,True)
label('2022 annual embeddings + Sentinel-2 quarterly features | buffered spatial holdout',10,23,400,10,13)
for i,l in enumerate(layers):
    x=10+i*134
    label(l.name(),x,39,128,10,15,True)
    it=QgsLayoutItemMap(layout);place(it,x,51,128,118);it.setCrs(crs);it.setLayers([l]);it.setKeepLayerSet(True);it.storeCurrentLayerStyles();it.setKeepLayerStyles(True);it.zoomToExtent(extent);it.setFrameEnabled(True);it.setFrameStrokeColor(QColor('#bac6c3'))
    if i==0: ref=it
for j,(name,c) in enumerate(palette.items()):
    x=10+(j%4)*65;y=177+(j//4)*12;box(x,y,6,6,c);label(name.replace('_',' ').title(),x+8,y-1,55,8,11)
for j,(name,c) in enumerate([('Disagreement','#c63432'),('Agreement','#abbab7')]):
    y=177+j*12;box(278,y,6,6,c);label(name,286,y-1,122,8,11)
label('98.50% accuracy     |     95.49% balanced accuracy     |     95.57% macro F1',10,212,400,14,17,True)
label('3,482 correct / 3,535 held-out parcels   |   28 test blocks   |   53 disagreements',10,229,400,10,13)
label('Spatial split: 3 km blocks, 300 m point exclusion buffer; 8,291 development parcels.',10,244,400,9,11)
label('One interior sample per parcel. Blank areas not evaluated. Same-year regional benchmark only.',10,256,400,9,11)
label('Ibrahim Kabore | AlphaEarth, Sentinel-2, RVO/PDOK BRP 2022 | UTM 32N | November 2026',10,274,400,9,10)
layout.setReferenceMap(ref);p.layoutManager().addLayout(layout);p.setFilePathStorage(Qgis.FilePathType.Relative);p.setFileName(str(out/'AlphaEarth_Groningen.qgz'));assert p.write()
e=QgsLayoutExporter(layout);im=QgsLayoutExporter.ImageExportSettings();im.dpi=300;pdf=QgsLayoutExporter.PdfExportSettings();pdf.dpi=300
assert e.exportToImage(str(out/'AlphaEarth_Groningen.png'),im)==QgsLayoutExporter.Success
assert e.exportToPdf(str(out/'AlphaEarth_Groningen.pdf'),pdf)==QgsLayoutExporter.Success
print('Exported',len(p.mapLayers()),'layers')
