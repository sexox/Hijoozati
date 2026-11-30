from pathlib import Path
p=Path("project/app/src/main/java/com/hijoozati/app/MainActivity.kt")
s=p.read_text(encoding="utf-8")
def rep(a,b,n):
 global s
 if a not in s: raise SystemExit("Patch mismatch: "+n)
 s=s.replace(a,b,1)
rep('''private object Palette {
    val bg=Color.rgb(7,8,15); val surface=Color.rgb(15,16,28); val surface2=Color.rgb(23,22,39)
    val purple=Color.rgb(151,74,255); val gold=Color.rgb(244,194,92); val white=Color.rgb(246,247,252)
    val muted=Color.rgb(157,163,181); val green=Color.rgb(62,190,139); val red=Color.rgb(225,83,103); val fixed=Color.rgb(176,112,255)
}''','''private object Palette {
    val bg=Color.rgb(5,8,16); val surface=Color.rgb(10,16,29); val surface2=Color.rgb(16,25,43)
    val purple=Color.rgb(116,76,224); val gold=Color.rgb(65,132,255); val white=Color.rgb(245,248,255)
    val muted=Color.rgb(151,164,187); val green=Color.rgb(40,220,125); val red=Color.rgb(235,48,65); val fixed=Color.rgb(151,87,255)
    val navy=Color.rgb(8,18,38); val blue=Color.rgb(30,86,190)
}''',"palette")
rep('''private fun panel(r:Int=18,accent:Boolean=false)=GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Palette.surface2,Palette.surface)).apply{cornerRadius=dp(r).toFloat();setStroke(dp(1),if(accent)Palette.gold else Color.rgb(57,55,83))}''','''private fun panel(r:Int=18,accent:Boolean=false)=GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Color.argb(218,24,39,63),Color.argb(196,8,15,29))).apply{cornerRadius=dp(r).toFloat();setStroke(dp(1),if(accent)Color.argb(210,68,132,255) else Color.argb(125,123,151,190))}''',"glass panels")
rep('''background=if(accent) GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Color.rgb(142,55,244),Color.rgb(82,31,166))).apply{cornerRadius=dp(15).toFloat();setStroke(dp(1),Color.rgb(190,137,255))}
    else GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Color.rgb(37,34,57),Color.rgb(19,19,32))).apply{cornerRadius=dp(15).toFloat();setStroke(dp(1),Color.rgb(75,68,105))}''','''background=if(accent) GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Color.rgb(32,94,210),Color.rgb(10,34,78))).apply{cornerRadius=dp(15).toFloat();setStroke(dp(1),Color.rgb(82,150,255))}
    else GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Color.rgb(25,37,57),Color.rgb(8,15,28))).apply{cornerRadius=dp(15).toFloat();setStroke(dp(1),Color.rgb(64,88,125))}''',"button palette")
rep('''root.addView(nav(),LinearLayout.LayoutParams(-1,dp(64)));setContentView(root)}''','''root.addView(nav(),LinearLayout.LayoutParams(-1,dp(64)));setContentView(root);content.alpha=0f;content.translationY=dp(8).toFloat();content.animate().alpha(1f).translationY(0f).setDuration(260).start();for(i in 0 until content.childCount){val v=content.getChildAt(i);v.alpha=0f;v.translationY=dp(7).toFloat();v.animate().alpha(1f).translationY(0f).setStartDelay((i*22L).coerceAtMost(180L)).setDuration(230).start()}}''',"page transitions")
rep('''  setOnClickListener{action()}
 }''','''  setOnClickListener{action()}
  setOnTouchListener{v,event->when(event.action){android.view.MotionEvent.ACTION_DOWN->v.animate().scaleX(.97f).scaleY(.97f).setDuration(80).start();android.view.MotionEvent.ACTION_UP,android.view.MotionEvent.ACTION_CANCEL->v.animate().scaleX(1f).scaleY(1f).setDuration(130).start()};false}
 }''',"button press animation")

rep('''top.addView(btn("＋ ثابت",{page="fixed";showApp()},true),LinearLayout.LayoutParams(dp(86),dp(46)))
  content.addView(top,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(5)})
  gap(10);weekPicker();''','''top.addView(btn("＋ ثابت",{page="fixed";showApp()},true),LinearLayout.LayoutParams(dp(82),dp(46)))
  content.addView(top,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(5)})
  val tools=LinearLayout(this).apply{orientation=0}
  tools.addView(btn("حجز سريع",{quickBooking()},true),LinearLayout.LayoutParams(0,dp(43),1f).apply{marginEnd=dp(4)})
  tools.addView(btn("بحث شامل",{searchBookings()},false),LinearLayout.LayoutParams(0,dp(43),1f).apply{marginStart=dp(4)})
  content.addView(tools,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(7)})
  gap(10);weekPicker();''',"booking shortcuts")
rep('''.setNegativeButton("إغلاق",null).setNeutralButton("حذف الحجز"){_,_->db.deleteBooking(b.id);showApp()}.show()}''','''.setNeutralButton("نسخ الحجز"){_,_->copyBooking(b)}.setNegativeButton("حذف الحجز"){_,_->db.deleteBooking(b.id);showApp()}.show()}''',"copy action")
rep(''' private fun weekPicker(){''',''' private fun quickBooking(){bookingDialog(null,15)}
 private fun copyBooking(b:Booking){
  val date=selectedDate
  val c=Calendar.getInstance().apply{time=SimpleDateFormat("yyyy-MM-dd",Locale.US).parse(date)?:time}
  DatePickerDialog(this,{_,y,m,d->val target=String.format(Locale.US,"%04d-%02d-%02d",y,m+1,d);val ok=db.saveBooking(target,false,weekday(target),b.hour,b.teams,null,null);if(ok){selectedDate=target;Toast.makeText(this,"تم نسخ الحجز بنجاح",Toast.LENGTH_SHORT).show();showApp()}else Toast.makeText(this,"لا يمكن النسخ: الموعد متعارض مع حجز آخر",Toast.LENGTH_LONG).show()},c.get(Calendar.YEAR),c.get(Calendar.MONTH),c.get(Calendar.DAY_OF_MONTH)).show()
 }
 private fun searchBookings(){
  val field=EditText(this).apply{hint="ابحث باسم الفريق أو التاريخ";setSingleLine(true)}
  AlertDialog.Builder(this).setTitle("البحث الشامل عن الحجوزات").setView(field).setPositiveButton("بحث"){_,_->
   val q=field.text.toString().trim().lowercase(Locale.getDefault())
   if(q.isBlank()){Toast.makeText(this,"اكتب اسم الفريق أو التاريخ",Toast.LENGTH_SHORT).show();return@setPositiveButton}
   val hits=db.allBookings().filter{it.teams.lowercase(Locale.getDefault()).contains(q)||it.date.contains(q)||dateLabel(it.date).contains(q)||(it.recurring&&days[it.weekday].contains(q))}
   if(hits.isEmpty())Toast.makeText(this,"لا توجد نتائج",Toast.LENGTH_SHORT).show() else AlertDialog.Builder(this).setTitle("نتائج البحث ("+hits.size+")").setItems(hits.map{if(it.recurring)days[it.weekday]+" • "+hour(it.hour)+" • "+it.teams+" • ثابت" else dateLabel(it.date)+" • "+hour(it.hour)+" • "+it.teams}.toTypedArray()){_,i->bookingDetails(hits[i])}.setNegativeButton("إغلاق",null).show()
  }.setNegativeButton("إلغاء",null).show()
 }
 private fun weekPicker(){''',"booking helpers")
rep('''private fun morePage(){head("المزيد","إدارة بيانات النادي وتقارير الأداء");card("الحجوزات الثابتة"''','''private fun morePage(){head("المزيد","إدارة بيانات النادي وتقارير الأداء");card("مركز الإشعارات","ملخص المواعيد القادمة والتنبيهات",){notificationCenter()};card("الحجوزات الثابتة"''',"notification entry")
rep(''' private fun statsPage(){''',''' private fun notificationCenter(){
  val today=dateStr(Calendar.getInstance());val upcoming=db.allBookings().filter{!it.recurring&&it.date>=today}.sortedWith(compareBy<Booking>{it.date}.thenBy{it.hour}).take(20)
  val lines=upcoming.map{dateLabel(it.date)+" • "+hour(it.hour)+"\\n"+it.teams}.toTypedArray()
  AlertDialog.Builder(this).setTitle("مركز الإشعارات").setItems(lines){_,i->bookingDetails(upcoming[i])}.setMessage(if(lines.isEmpty())"لا توجد مواعيد قادمة حالياً" else "المواعيد القادمة المسجلة").setPositiveButton("حسناً",null).show()
 }
 private fun statsPage(){''',"notification center")
s=s.replace("Palette.gold","Palette.blue")
s=s.replace("Color.rgb(27,24,43),Color.rgb(13,14,25)","Color.rgb(17,29,49),Color.rgb(5,11,22)")
s=s.replace("Color.rgb(62,55,87)","Color.rgb(47,75,115)")
s=s.replace("Color.rgb(93,48,135),Color.rgb(48,34,73)","Color.rgb(22,76,164),Color.rgb(9,31,70)")
s=s.replace("Color.rgb(151,91,207)","Color.rgb(65,132,255)")
for marker in ["android.view.MotionEvent.ACTION_DOWN","private fun quickBooking()","private fun copyBooking(b:Booking)","private fun searchBookings()","private fun notificationCenter()","Color.argb(218,24,39,63)","content.animate()"]:
 if marker not in s: raise SystemExit("Missing validation marker: "+marker)
p.write_text(s,encoding="utf-8")
print("Hijoozati upgrade applied")
