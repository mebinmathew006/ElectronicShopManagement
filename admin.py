from flask import *
from database import *
import uuid
admin=Blueprint('admin',__name__)
 

@admin.route('/adminhome',methods=['get','post'])
def adminhome():
	return render_template('adminhome.html')



@admin.route('/admin_manage_category',methods=['get','post'])
def admin_manage_category():
	data={}
	if 'submit' in request.form:
		cat=request.form['cat']
		q="select * from category where category='%s'"%(cat)
		res=select(q)
		if res:
			flash('THIS CATEGORY IS ALREADY ADDED')
			return redirect(url_for('admin.admin_manage_category'))
		else:
			q="insert into category values(NULL,'%s')"%(cat)
			lid=insert(q)
			return redirect(url_for('admin.admin_manage_category'))

	q="select * from category"
	res=select(q)
	if res:
		data['category']=res
		print(res)
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
	else:
		action=None
	if action=='delete':
		q="delete from category where category_id='%s'"%(id)
		delete(q)
		return redirect(url_for('admin.admin_manage_category'))
	if action=='update':
		q="select * from category where category_id='%s'"%(id)
		data['updater']=select(q)
	if 'update' in request.form:
		cat=request.form['cat']
		q="update category set category='%s' where category_id='%s'"%(cat,id)
		update(q)
		return redirect(url_for('admin.admin_manage_category'))
	return render_template('admin_manage_category.html',data=data)


@admin.route('/admin_manage_subcategory',methods=['get','post'])
def admin_manage_subcategory():
	data={}
	catid=request.args['catid']
	cat=request.args['cat']
	data['cat']=cat
	data['catid']=catid
	if 'submit' in request.form:
		subcat=request.form['subcat']
		q="select * from subcategory where category_id='%s' and subcategory='%s'"%(catid,subcat)
		res=select(q)
		if res:
			flash('THIS IS ALREADY IN SUBCATEGORY OF +cat ')
			return redirect(url_for('admin.admin_manage_subcategory'))
		else:
			q="insert into subcategory values(NULL,'%s','%s')"%(catid,subcat)
			lid=insert(q)
			return redirect(url_for('admin.admin_manage_subcategory',catid=catid,cat=cat))

	q="select * from subcategory"
	res=select(q)
	if res:
		data['subcat']=res
		print(res)
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
	else:
		action=None
	if action=='delete':
		q="delete from subcategory where subcategory_id='%s'"%(id)
		delete(q)
		return redirect(url_for('admin.admin_manage_subcategory',catid=catid,cat=cat))
	# if action=='update':
	# 	q="select * from category where category_id='%s'"%(id)
	# 	data['updater']=select(q)
	# if 'update' in request.form:
	# 	cat=request.form['cat']
	# 	q="update category set category='%s' where category_id='%s'"%(cat,id)
	# 	update(q)
	# 	return redirect(url_for('admin.admin_manage_subcategory'))
	return render_template('admin_manage_subcategory.html',data=data)


@admin.route('/admin_manage_brand',methods=['get','post'])
def admin_manage_brand():
	data={}
	if 'submit' in request.form:
		brand=request.form['brand_name']
		q="select * from brand where brand_name='%s'"%(brand)
		res=select(q)
		if res:
			flash('THIS BRAND IS ALREADY ADDED')
			return redirect(url_for('admin.admin_manage_brand'))
		else:
			q="insert into brand values(NULL,'%s')"%(brand)
			lid=insert(q)
			return redirect(url_for('admin.admin_manage_brand'))

	q="select * from brand"
	res=select(q)
	if res:
		data['brand']=res
		print(res)
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
	else:
		action=None
	if action=='delete':
		q="delete from brand where brand_id='%s'"%(id)
		delete(q)
		return redirect(url_for('admin.admin_manage_brand'))
	if action=='update':
		q="select * from brand where brand_id='%s'"%(id)
		data['updater']=select(q)
	if 'update' in request.form:
		brand=request.form['brand']
		q="update brand set brand_name='%s' where brand_id='%s'"%(brand,id)
		update(q)
		return redirect(url_for('admin.admin_manage_brand'))
	return render_template('admin_manage_brand.html',data=data)

@admin.route('/admin_manage_device',methods=['get','post'])
def admin_manage_device():
	data={}
	q="select * from brand"
	res=select(q)
	data['brand']=res
	q="select * from subcategory"
	res=select(q)
	data['subcat']=res
	if 'submit' in request.form:
		device=request.form['device']
		subcat=request.form['subcat']
		brand=request.form['brand']
		
		q="insert into device values(NULL,'%s','%s','%s')"%(subcat,brand,device)
		lid=insert(q)
		return redirect(url_for('admin.admin_manage_device'))

	q="select * from device inner join brand using(brand_id) inner join subcategory using(subcategory_id) inner join category using(category_id)"
	res=select(q)
	if res:
		data['device']=res
		print(res)
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
	else:
		action=None
	if action=='delete':
		q="delete from device where device_id='%s'"%(id)
		delete(q)
		return redirect(url_for('admin.admin_manage_device'))
	if action=='update':
		q="select * from device inner join subcategory using(subcategory_id) inner join brand using(brand_id) where device_id='%s'"%(id)
		data['updater']=select(q)
		print(data['updater'])
	if 'update' in request.form:
		device=request.form['device']
		subcat=request.form['subcat']
		brand=request.form['brand']
		q="update device set devicename='%s',subcategory_id='%s',brand_id='%s' where device_id='%s'"%(device,subcat,brand,id)
		update(q)
		return redirect(url_for('admin.admin_manage_device'))
	return render_template('admin_manage_device.html',data=data)

@admin.route('/admin_manage_staff',methods=['get','post'])
def admin_manage_staff():
	data={}
	if 'submit' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		ph=request.form['phone']
		email=request.form['email']
		designation=request.form['designation']
		uname=request.form['uname']
		password=request.form['password']
		q="select * from login where username='%s'"%(uname)
		res=select(q)
		if res:
			flash('THIS USER NAME  ALREADY TAKEN BY ANOTHER USER')
			return redirect(url_for('admin.admin_manage_staff'))
		else:
			q="insert into login values('%s','%s','staff')"%(uname,password)
			lid=insert(q)
			q="insert into staff values(NULL,'%s','%s','%s','%s','%s','%s')"%(uname,fname,lname,ph,email,designation)
			insert(q)
			return redirect(url_for('admin.admin_manage_staff'))
	q="select * from staff"
	res=select(q)
	if res:
		data['staff']=res
		print(res)
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
	else:
		action=None
	if action=='delete':
		q="delete from staff where staff_id='%s'"%(id)
		delete(q)
		return redirect(url_for('admin.admin_manage_staff'))
	if action=='update':
		q="select * from staff where staff_id='%s'"%(id)
		data['updater']=select(q)
	if 'update' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		ph=request.form['phone']
		email=request.form['email']
		designation=request.form['designation']
		q="update staff set phone='%s',email='%s',designation='%s' where staff_id='%s'"%(ph,email,designation,id)
		update(q)
		return redirect(url_for('admin.admin_manage_staff'))
	return render_template('admin_manage_staff.html',data=data)

@admin.route('/admin_view_customer',methods=['get','post'])
def admin_view_customer():
	data={}
	q="select * from customer"
	res=select(q)
	print(res)
	data['customer']=res
	return render_template('admin_view_customer.html',data=data)


@admin.route('/admin_view_request',methods=['get','post'])
def admin_view_request():
	data={}
	q="select * from staff"
	res=select(q)
	data['staff']=res

	q="select * from request inner join customer using(customer_id) inner join device using(device_id) inner join brand using(brand_id) inner join subcategory using(subcategory_id) inner join category using(category_id)"
	res=select(q)
	print(res)
	data['request']=res
	if 'action' in request.args:
		rid=request.args['rid']
		data['rid']=rid
	if 'submit' in request.form:
		staff=request.form['staff']
		q="insert into assignstaff values(NULL,'%s','%s','assigned')"%(rid,staff)
		insert(q)
		q="update request set status='assign to staff' where request_id='%s'"%(rid)
		update(q)
		return redirect(url_for('admin.admin_view_request'))
	return render_template('admin_view_request.html',data=data)


@admin.route('/admin_view_feedback',methods=['get','post'])
def admin_view_feedback():
	data={}
	q="SELECT * FROM feedback INNER JOIN branches using(branch_id) inner join admins using(admin_id)"
	res=select(q)
	data['feedbacks']=res
	print(res)
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
		if action=="update":
			q="select * from feedback inner join admins using(admin_id) where feedback_id='%s' "%(id)
			res=select(q)
			data['updater']=res
	if 'update' in request.form:
		reply=request.form['reply']
		q="update feedback set reply='%s' where feedback_id='%s'"%(reply,id)
		update(q)
		return redirect(url_for('admin.admin_view_feedback'))
	return render_template('admin_view_feedback.html',data=data)


@admin.route('/admin_review_andrate',methods=['get','post'])
def admin_review_andrate():
	data={}
	q="select * from review_rating inner join branches using(branch_id) inner join customers using(customer_id)"
	res=select(q)
	print(res)
	data['rating']=res
	print(res)
	# q="select * from feedback inner join branches using(branch_id) where admin_id='%s'"%(cid)	
	# res=select(q)
	# data['fb']=res
	# print(res)
	return render_template('admin_review_andrate.html',data=data)
  

@admin.route('/admin_view_complaints',methods=['get','post'])
def admin_view_complaints():
	data={}
	q="SELECT * FROM user INNER JOIN complaint USING(user_id)"
	res=select(q)
	data['complaints']=res
	if 'action' in request.args:
		action=request.args['action']
		id=request.args['id']
		if action=="update":
			q="select * from complaint inner join user using(user_id) where complaint_id='%s' "%(id)
			res=select(q)
			data['updater']=res
	if 'update' in request.form:
		reply=request.form['reply']
		q="update complaint set reply='%s' where complaint_id='%s'"%(reply,id)
		update(q)
		return redirect(url_for('admin.admin_view_complaints'))
	return render_template('admin_view_complaints.html',data=data)

