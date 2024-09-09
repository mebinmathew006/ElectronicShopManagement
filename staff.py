from flask import *
from database import *
staff=Blueprint('staff',__name__)

@staff.route('/staffhome',methods=['get','post'])
def staffhome():
	sname=session['sname']
	sid=session['sid']
	return render_template('staffhome.html',sname=sname)

@staff.route('/staff_view_assigned',methods=['get','post'])
def staff_view_assigned():
	data={}
	sid=session['sid']
	
	q="select *,assignstaff.status as astatus from  assignstaff inner join request using(request_id) inner join customer using(customer_id) inner join device using(device_id) inner join brand using(brand_id) inner join subcategory using(subcategory_id) inner join category using(category_id) where staff_id='%s'"%(sid)
	res=select(q)
	print(res)
	data['request']=res
	if 'action' in request.args:
		rid=request.args['rid']
		data['rid']=rid
		action=request.args['action']
	else:
		action=None
	if action=='upsta':
		data['rid']=rid
	if 'submit' in request.form:
		upsta=request.form['upsta']
		q="update assignstaff set status='%s' where request_id='%s'"%(upsta,rid)
		update(q)
		q="update request set status='%s' where request_id='%s'"%(upsta,rid)
		update(q)
		return redirect(url_for('staff.staff_view_assigned'))
	if action=='setamt':
		q="select * from request where request_id='%s'"%(rid)
		res=select(q)
		data['setamt']=res
	if 'set' in request.form:
		amt=request.form['amt']
		q="update request set amount='%s' where request_id='%s'"%(amt,rid)
		update(q)
		return redirect(url_for('staff.staff_view_assigned'))	
	return render_template('staff_view_assigned.html',data=data)


@staff.route('/staff_update_work',methods=['get','post'])
def staff_update_work():
	data={}
	sname=session['sname']
	sid=session['sid']
	rid=request.args['rid']
	q="select * from `condition` where request_id='%s'"%(rid)
	print(q)
	res=select(q)
	if res:
		data['work']=res
		print(res)
	if 'submit' in  request.form:
		condition=request.form['condition']
		q="select * from `condition` where request_id='%s'"%(rid)
		res=select(q)
		if res:
			q="update `condition` set `condition`='%s' where condition_id='%s'"%(condition,rid)
			print(q)
			update(q)
		else:
			q="insert into `condition` values(NULL,'%s','%s')"%(rid,condition)
			insert(q)
		return redirect(url_for('staff.staff_update_work',rid=rid))
	return render_template('staff_update_work.html',data=data)