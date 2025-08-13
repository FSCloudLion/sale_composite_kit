# -*- coding: utf-8 -*-
{
    "name": "Sales Custom Extensions",
    "version": "18.0.1.0.0",
    "summary": "Small customizations on top of Sales",
    "author": "CloudLion",
    "license": "LGPL-3",
    "depends": [
        "sale",            # base Sales (models)
        "sale_management"  # UI/views/menus for the Sales app
    ],
    "data": [
        "views/sale_order_views.xml",
        # add more XML/CSV files here if needed
    ],
    "application": False,
    "installable": True,
}