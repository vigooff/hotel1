#-*- coding: utf-8 -*-

{
	"name": "Addon Name",
	"version": "1.0",
	"depends": [
		"sale",
		"stock",
		"account",
		"om_account_accountant"
	],
	"author": "PT. Cendana Teknika Utama",
	"category": "Utility",
	"website": "http://cendana2000.com",
	"images": [
		"static/description/images/main_screenshot.jpg"
	],
	"price": "100",
	"license": "OPL-1",
	"currency": "USD",
	"summary": "",
	"description": "",
	"data": [
		"security/groups.xml",
		"security/ir.model.access.csv",
		"view/menu.xml",
		"view/room_type.xml",
		"report/room_type.xml",
		"view/room_variant.xml",
		"report/room_variant.xml",
		"view/amenity.xml",
		"report/amenity.xml",
		"view/room.xml",
		"report/room.xml",
		"view/amenity_type.xml",
		"report/amenity_type.xml",
		"view/maintenance.xml",
		"report/maintenance.xml",
		"data/sequence_maintenance.xml",
		"view/booking.xml",
		"report/booking.xml",
		"view/order_line.xml",
		"view/account_move.xml",
		"report/account_move.xml"
	],
	"installable": True,
	"auto_install": False,
	"application": True,
	"namespace": "smk",
	"odooVersion": 18,
	"menus": [
		"Front Office",
		"Back Office",
		"Inventory Management",
		"AccounBng &amp; Finance",
		"ReporBng &amp; Analysis"
	]
}