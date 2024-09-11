from flask import *
from database import *
customer=Blueprint('customer',__name__)

@customer.route('/customerhome',methods=['get','post'])
def customerhome():
	cid=session['cid']
	cname=session['cname']
	return render_template('customerhome.html',cname=cname)

@customer.route('/customer_view_device',methods=['get','post'])
def customer_view_device():
	data={}
	q="select * from device inner join brand using(brand_id) inner join subcategory using(subcategory_id) inner join category using(category_id)"
	res=select(q)
	if res:
		data['device']=res
		print(res)
	
	return render_template('customer_view_device.html',data=data)

@customer.route('/customer_send_rqst',methods=['get','post'])
def customer_send_rqst():
	cid=session['cid']
	did=request.args['did']
	if 'pay' in request.form:
		mno=request.form['mno']
		subject=request.form['subject']
		faults=request.form['faults']
		q="insert into request values(NULL,'%s','%s','%s','%s','%s','pending',NOW(),'initial payment paid')"%(cid,did,mno,subject,faults)
		insert(q)
		flash("YOUR REQUEST SEND SUCESSFULLY")
		return redirect(url_for('customer.customer_view_device'))
	return render_template('customer_send_rqst.html')




@customer.route('/customer_view_request',methods=['get','post'])
def customer_view_request():
	data={}
	
	q="select * from request inner join device using(device_id) inner join brand using(brand_id) inner join subcategory using(subcategory_id) inner join category using(category_id)"
	res=select(q)
	print(res)
	data['request']=res
	
	if 'action' in request.args:
		amt=request.args['amt']
		rid=request.args['rid']
		q="select * from payment where request_id='%s'"%(rid)
		res=select(q)
		if res:
			flash("ALREADY PAID")
		else:
			data['amt']=amt
		if 'pay' in request.form:
			q="insert into payment values(NULL,'%s','%s',curdate())"%(rid,amt)
			insert(q)
			q="update request set status='paid' where request_id='%s'"%(rid)
			update(q)
			q="update assignstaff set status='paid' where request_id='%s'"%(rid)
			update(q)
			flash("payment sucessfull")
			return redirect(url_for('customer.customer_view_request'))
	return render_template('customer_view_request.html',data=data)


@customer.route('/customer_viewstaff',methods=['get','post'])
def customer_viewstaff():
	data={}
	rid=request.args['rid']
	q="select * from assignstaff inner join staff using(staff_id) where request_id='%s'"%(rid)
	res=select(q)
	data['staff']=res
	print(res)
	
	return render_template('customer_viewstaff.html',data=data)

@customer.route('/customer_view_conditions',methods=['get','post'])
def customer_view_conditions():
	data={}
	rid=request.args['rid']
	q="select * from `condition` where request_id='%s'"%(rid)
	print(q)
	res=select(q)
	if res:
		data['work']=res
		print(res)
	
	return render_template('customer_view_conditions.html',data=data)