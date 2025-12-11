# QGIS Automation Script - Site Boundary Generator

# Engineer: Vishal

# Usage: Run inside QGIS Python Console



from qgis.core import (

    QgsVectorLayer, QgsFeature, QgsGeometry, 

    QgsPointXY, QgsProject, QgsField

)

from PyQt5.QtCore import QVariant



def create_site():

    # 1. Create a temporary memory layer

    layer = QgsVectorLayer("Polygon?crs=epsg:4326", "Construction Site A", "memory")

    pr = layer.dataProvider()



    # 2. Add attributes

    pr.addAttributes([

        QgsField("Site_ID", QVariant.Int), 

        QgsField("Engineer", QVariant.String)

    ])

    layer.updateFields()



    # 3. Create the Geometry (Square Plot)

    feature = QgsFeature()

    p1 = QgsPointXY(76.500, 30.960)

    p2 = QgsPointXY(76.501, 30.960)

    p3 = QgsPointXY(76.501, 30.961)

    p4 = QgsPointXY(76.500, 30.961)



    feature.setGeometry(QgsGeometry.fromPolygonXY([[p1, p2, p3, p4]]))

    feature.setAttributes([101, "Vishal"])



    # 4. Add to the map

    pr.addFeature(feature)

    layer.updateExtents() 

    QgsProject.instance().addMapLayer(layer)

    print("Site Boundary Layer Created Successfully.")



if __name__ == "__console__":

    create_site()
