{
    'name': 'Médiathèque — bons de commande',
    'summary': "Exercice à rendre du chapitre 10 : les rapports PDF",
    'version': '19.0.1.0.0',
    'category': 'Training',
    'author': 'HELB — Cours ERP',
    'license': 'LGPL-3',
    # web : pour la mise en page des rapports (web.external_layout)
    'depends': ['web'],
    'data': [
        'security/ir.model.access.csv',
        'views/order_views.xml',
        'report/order_report.xml',
        'data/order_data.xml',
    ],
    'application': True,
}
