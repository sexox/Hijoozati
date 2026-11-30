from pathlib import Path
p=Path("project/app/src/main/java/com/hijoozati/app/MainActivity.kt")
s=p.read_text(encoding="utf-8")
def rep(a,b,n):
 global s
 if a not in s: raise SystemExit("Patch mismatch: "+n)
 s=s.replace(a,b,1)
# Add booking notes with a non-destructive SQLite migration.
rep('data class Booking(val id:Long,val date:String,val recurring:Boolean,val weekday:Int,val hour:Int,val teams:String,val tournamentId:Long?,val result:String)',
'data class Booking(val id:Long,val date:String,val recurring:Boolean,val weekday:Int,val hour:Int,val teams:String,val tournamentId:Long?,val result:String,val note:String="")',"booking model")
rep('SQLiteOpenHelper(c,"hijoozati.db",null,6)','SQLiteOpenHelper(c,"hijoozati.db",null,7)',"database version")
rep("""result TEXT NOT NULL DEFAULT '')")""","""result TEXT NOT NULL DEFAULT '',note TEXT NOT NULL DEFAULT '')")""","new database note column")
rep('if(old<6){d.execSQL("CREATE TABLE IF NOT EXISTS tournament_groups(tournament_id INTEGER NOT NULL,team_id INTEGER NOT NULL,group_name TEXT NOT NULL,PRIMARY KEY(tournament_id,team_id))")}\n }',
'if(old<6){d.execSQL("CREATE TABLE IF NOT EXISTS tournament_groups(tournament_id INTEGER NOT NULL,team_id INTEGER NOT NULL,group_name TEXT NOT NULL,PRIMARY KEY(tournament_id,team_id))")}\n  if(old<7){try{d.execSQL("ALTER TABLE bookings ADD COLUMN note TEXT NOT NULL DEFAULT \'\'")}catch(_:Exception){}}\n }',"safe migration")
rep("SELECT id,date,recurring,weekday,hour,teams,tournament_id,result FROM bookings ORDER BY date,weekday,hour","SELECT id,date,recurring,weekday,hour,teams,tournament_id,result,note FROM bookings ORDER BY date,weekday,hour","booking query")
rep("it.getString(7)))","it.getString(7),it.getString(8)))","booking note mapping")
rep("fun bookingsFor(date:String):List<Booking>{val w=weekday(date);return allBookings().filter{(it.recurring&&it.weekday==w)||(!it.recurring&&it.date==date)}.sortedBy{if(it.hour==0)24 else it.hour}}",
"fun bookingsFor(date:String):List<Booking>{val w=weekday(date);return allBookings().filter{(it.recurring&&it.weekday==w&&it.date<=date)||(!it.recurring&&it.date==date)}.sortedBy{if(it.hour==0)24 else it.hour}}","fixed start-date display")
rep("fun conflict(date:String,rec:Boolean,w:Int,h:Int,except:Long?):Boolean{val target=weekday(date);return allBookings().any{b->b.id!=except&&b.hour==h&&when{rec&&b.recurring->w==b.weekday;rec->w==weekday(b.date);b.recurring->target==b.weekday;else->date==b.date}}}",
"fun conflict(date:String,rec:Boolean,w:Int,h:Int,except:Long?):Boolean{val target=weekday(date);return allBookings().any{b->b.id!=except&&b.hour==h&&when{rec&&b.recurring->w==b.weekday;rec->w==weekday(b.date)&&b.date>=date;b.recurring->date>=b.date&&target==b.weekday;else->date==b.date}}}","weekly overlap and future start conflicts")
rep("fun saveBooking(date:String,rec:Boolean,w:Int,h:Int,teams:String,tournament:Long?,id:Long?):Boolean{","fun saveBooking(date:String,rec:Boolean,w:Int,h:Int,teams:String,tournament:Long?,id:Long?,note:String=\"\"):Boolean{","save notes")
rep('put("tournament_id",tournament)}','put("tournament_id",tournament);put("note",note)}',"save note value")
# Welcome experience, shown once and stored locally.
rep("override fun onCreate(b:Bundle?){super.onCreate(b);db=LocalDb(this);window.statusBarColor=Palette.bg;window.navigationBarColor=Palette.bg;showApp()}",
"override fun onCreate(b:Bundle?){super.onCreate(b);db=LocalDb(this);window.statusBarColor=Palette.bg;window.navigationBarColor=Palette.bg;showApp();if(!getSharedPreferences(\"hijoozati_ui\",0).getBoolean(\"welcome_seen\",false))welcomeScreen()}","welcome entry")
rep(" private fun dp(v:Int)=",''' private fun welcomeScreen(){
  val panel=LinearLayout(this).apply{orientation=1;gravity=Gravity.CENTER;background=GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(Color.rgb(25,55,102),Color.rgb(7,16,33))).apply{cornerRadius=dp(22).toFloat();setStroke(dp(1),Color.rgb(75,139,240))};setPadding(dp(22),dp(22),dp(22),dp(18))}
  panel.addView(txt("GOAL X",27f,Palette.white,true));panel.addView(txt("إدارة ملعبك باحترافية",13f,Color.rgb(190,213,250),true))
  panel.addView(txt("كل الحجوزات والفرق والبطولات في مكان واحد.",11f,Palette.muted).apply{setPadding(0,dp(10),0,dp(10))})
  val dialog=AlertDialog.Builder(this).setView(panel).setPositiveButton("ابدأ الآن"){_,_->getSharedPreferences("hijoozati_ui",0).edit().putBoolean("welcome_seen",true).apply()}.setCancelable(false).create()
  dialog.setOnShowListener{dialog.window?.setBackgroundDrawableResource(android.R.color.transparent);dialog.getButton(-1)?.setTextColor(Palette.blue)};dialog.show()
 }
 private fun dp(v:Int)=''',"welcome dialog")
# Dashboard occupancy progress.
rep("  content.addView(section)\n  val stats=listOf(","""  content.addView(section)
  val percent=(todays.size*10).coerceAtMost(100)
  val occupancy=LinearLayout(this).apply{orientation=1;background=panel(15);setPadding(dp(12),dp(9),dp(12),dp(9))}
  val occHead=LinearLayout(this).apply{orientation=0;gravity=Gravity.CENTER_VERTICAL}
  occHead.addView(txt("إشغال اليوم",11f,Palette.white,true).apply{gravity=Gravity.RIGHT},LinearLayout.LayoutParams(0,-2,1f));occHead.addView(txt("$percent%",12f,Palette.blue,true))
  occupancy.addView(occHead)
  val bar=ProgressBar(this,null,android.R.attr.progressBarStyleHorizontal).apply{max=100;progress=percent;progressTintList=ColorStateList.valueOf(Palette.blue);progressBackgroundTintList=ColorStateList.valueOf(Color.rgb(38,53,75))}
  occupancy.addView(bar,LinearLayout.LayoutParams(-1,dp(7)).apply{topMargin=dp(7)})
  content.addView(occupancy,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(8)})
  val stats=listOf(""","daily occupancy")
# Add future bookings to dashboard.
rep(" } private fun bookingPage(){",'''  gap(15);head("المواعيد القادمة","أقرب الحجوزات المسجلة")
  val upcoming=db.allBookings().filter{!it.recurring&&it.date>today}.sortedWith(compareBy<Booking>{it.date}.thenBy{it.hour}).take(5)
  if(upcoming.isEmpty())content.addView(txt("لا توجد حجوزات مستقبلية مسجلة",10.5f,Palette.muted).apply{gravity=Gravity.RIGHT})
  upcoming.forEach{b->val item=LinearLayout(this).apply{orientation=0;gravity=Gravity.CENTER_VERTICAL;background=panel(13);setPadding(dp(10),dp(7),dp(10),dp(7));val info=LinearLayout(this@MainActivity).apply{orientation=1;addView(txt(b.teams,12f,Palette.white,true).apply{gravity=Gravity.RIGHT});addView(txt("${dateLabel(b.date)} • ${days[weekday(b.date)]}",10f,Palette.muted).apply{gravity=Gravity.RIGHT})};addView(info,LinearLayout.LayoutParams(0,-2,1f));addView(txt(hour(b.hour),11f,Palette.blue,true));setOnClickListener{bookingDetails(b)}};content.addView(item,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(6)})}
  val recurring=db.fixedBookings().sortedBy{it.date}.take(5)
  recurring.forEach{b->val item=LinearLayout(this).apply{orientation=0;gravity=Gravity.CENTER_VERTICAL;background=panel(13);setPadding(dp(10),dp(7),dp(10),dp(7));addView(txt("${days[b.weekday]} • ${hour(b.hour)}",11f,Palette.fixed,true),LinearLayout.LayoutParams(0,-2,1f));addView(txt("ثابت أسبوعياً • يبدأ ${dateLabel(b.date)}",10f,Palette.muted));setOnClickListener{bookingDetails(b)}};content.addView(item,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(6)})}
 } private fun bookingPage(){''',"upcoming list")
# Date jump and today shortcut.
rep('  gap(10);weekPicker();content.addView(btn(if(showMonth)', '''  val dateTools=LinearLayout(this).apply{orientation=0}
  dateTools.addView(btn("اختيار تاريخ",{val c=Calendar.getInstance().apply{time=SimpleDateFormat("yyyy-MM-dd",Locale.US).parse(selectedDate)?:time};DatePickerDialog(this,{_,y,m,d->selectedDate=String.format(Locale.US,"%04d-%02d-%02d",y,m+1,d);monthCursor.set(y,m,d);showApp()},c.get(Calendar.YEAR),c.get(Calendar.MONTH),c.get(Calendar.DAY_OF_MONTH)).show()},false),LinearLayout.LayoutParams(0,dp(42),1f).apply{marginEnd=dp(4)})
  dateTools.addView(btn("اليوم",{selectedDate=dateStr(Calendar.getInstance());showApp()},false),LinearLayout.LayoutParams(dp(82),dp(42)).apply{marginStart=dp(4)})
  content.addView(dateTools,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(7)})
  gap(10);weekPicker();content.addView(btn(if(showMonth)''',"date navigation")
# Highlight current hour.
rep("  hours.forEach{h->\n   val at=dayBookings.filter{it.hour==h};","  val now=Calendar.getInstance();val isToday=selectedDate==dateStr(now);val currentHour=now.get(Calendar.HOUR_OF_DAY)\n  hours.forEach{h->\n   val at=dayBookings.filter{it.hour==h};","current time")
rep("val row=LinearLayout(this).apply{orientation=1;background=GradientDrawable(GradientDrawable.Orientation.LEFT_RIGHT,intArrayOf(if(available)Color.rgb(17,43,39) else if(fixed.isNotEmpty())Color.rgb(39,27,57) else Color.rgb(48,25,34),Palette.surface)).apply{cornerRadius=dp(14).toFloat();setStroke(dp(1),if(available)Color.rgb(36,103,83) else if(fixed.isNotEmpty())Color.rgb(106,65,151) else Color.rgb(111,48,60))};setPadding(dp(11),dp(5),dp(11),dp(5))}",
"val isCurrent=isToday&&h==currentHour\n   val row=LinearLayout(this).apply{orientation=1;background=GradientDrawable(GradientDrawable.Orientation.LEFT_RIGHT,intArrayOf(if(isCurrent)Color.rgb(37,54,91) else if(available)Color.rgb(17,43,39) else if(fixed.isNotEmpty())Color.rgb(39,27,57) else Color.rgb(48,25,34),Palette.surface)).apply{cornerRadius=dp(14).toFloat();setStroke(dp(if(isCurrent)2 else 1),if(isCurrent)Palette.blue else if(available)Color.rgb(36,103,83) else if(fixed.isNotEmpty())Color.rgb(106,65,151) else Color.rgb(111,48,60))};setPadding(dp(11),dp(5),dp(11),dp(5))}","current slot style")
rep("line.addView(txt(hour(h),14f,Palette.white,true),LinearLayout.LayoutParams(dp(76),dp(46)))","line.addView(txt(hour(h)+(if(isCurrent) \" • الآن\" else \"\"),14f,if(isCurrent)Palette.blue else Palette.white,true),LinearLayout.LayoutParams(dp(90),dp(46)))","current slot label")
# Booking notes input.
rep("  form.addView(teams,LinearLayout.LayoutParams(-1,dp(50)))\n  val dlg=","""  form.addView(teams,LinearLayout.LayoutParams(-1,dp(50)))
  val note=EditText(this).apply{hint="ملاحظات خاصة بالحجز (اختياري)";setText(old?.note?:"");setTextColor(Palette.white);setHintTextColor(Palette.muted);background=panel(12);setPadding(dp(10),dp(7),dp(10),dp(7));minLines=2;maxLines=3;gravity=Gravity.TOP or Gravity.RIGHT}
  form.addView(note,LinearLayout.LayoutParams(-1,dp(74)).apply{topMargin=dp(7)})
  val dlg=""","booking notes field")
rep("teams.text.toString().trim(),old?.tournamentId,old?.id);if(ok)","teams.text.toString().trim(),old?.tournamentId,old?.id,note.text.toString().trim());if(ok)","save regular note")
# Fixed subscription start date and notes.
rep('  val hours=(15..23).toList()+listOf(0);val hs=Spinner(this).apply{adapter=ArrayAdapter(this@MainActivity,android.R.layout.simple_spinner_dropdown_item,hours.map{hour(it)});setSelection(hours.indexOf(old?.hour?:15).coerceAtLeast(0))};form.addView(txt("الساعة",12f,Palette.muted,true));form.addView(hs)',
'''  var startDate=old?.date?.takeIf{it.isNotBlank()}?:selectedDate
  lateinit var startBtn:TextView
  startBtn=btn("تاريخ بداية الاشتراك: ${dateLabel(startDate)}",{val c=Calendar.getInstance().apply{time=SimpleDateFormat("yyyy-MM-dd",Locale.US).parse(startDate)?:time};DatePickerDialog(this,{_,y,m,d->startDate=String.format(Locale.US,"%04d-%02d-%02d",y,m+1,d);startBtn.text="تاريخ بداية الاشتراك: ${dateLabel(startDate)}"},c.get(Calendar.YEAR),c.get(Calendar.MONTH),c.get(Calendar.DAY_OF_MONTH)).show()})
  form.addView(startBtn)
  val hours=(15..23).toList()+listOf(0);val hs=Spinner(this).apply{adapter=ArrayAdapter(this@MainActivity,android.R.layout.simple_spinner_dropdown_item,hours.map{hour(it)});setSelection(hours.indexOf(old?.hour?:15).coerceAtLeast(0))};form.addView(txt("الساعة",12f,Palette.muted,true));form.addView(hs)''',"fixed start date")
rep('  val dlg=AlertDialog.Builder(this).setTitle(if(old==null)"إضافة حجز ثابت" else "تعديل الحجز الثابت").setView(form)',
'''  val note=EditText(this).apply{hint="ملاحظات الاشتراك (اختياري)";setText(old?.note?:"");setTextColor(Palette.white);setHintTextColor(Palette.muted);background=panel(12);setPadding(dp(10),dp(7),dp(10),dp(7));minLines=2;maxLines=3;gravity=Gravity.TOP or Gravity.RIGHT};form.addView(note,LinearLayout.LayoutParams(-1,dp(70)).apply{topMargin=dp(7)})
  val dlg=AlertDialog.Builder(this).setTitle(if(old==null)"إضافة حجز ثابت" else "تعديل الحجز الثابت").setView(form)''',"fixed notes")
rep("db.saveBooking(selectedDate,true,w,h,team.text.toString().trim(),null,old?.id)","db.saveBooking(startDate,true,w,h,team.text.toString().trim(),null,old?.id,note.text.toString().trim())","fixed start save")
# Show date and notes in details; require confirmation before destructive actions.
rep('setMessage("${days[b.weekday]} • ${hour(b.hour)}\\nمحجوز ثابت ويتكرر أسبوعياً")','setMessage("${days[b.weekday]} • ${hour(b.hour)}\\nيبدأ من: ${dateLabel(b.date)}\\nمحجوز ثابت ويتكرر أسبوعياً\\n${b.note}")',"fixed detail")
rep('setMessage("${dateLabel(b.date)}\\n${hour(b.hour)}\\nالمدة: ساعة واحدة")','setMessage("${dateLabel(b.date)}\\n${hour(b.hour)}\\nالمدة: ساعة واحدة\\n${b.note}")',"regular detail")
rep(' private fun bookingDetails(b:Booking){',''' private fun confirmDelete(b:Booking){AlertDialog.Builder(this).setTitle("تأكيد الحذف").setMessage("هل تريد حذف هذا الحجز نهائياً؟").setPositiveButton("حذف"){_,_->db.deleteBooking(b.id);Toast.makeText(this,"تم حذف الحجز",Toast.LENGTH_SHORT).show();showApp()}.setNegativeButton("إلغاء",null).show()}
 private fun bookingDetails(b:Booking){''',"delete confirmation helper")
rep('.setNeutralButton("حذف"){_,_->db.deleteBooking(b.id);showApp()}','.setNeutralButton("حذف"){_,_->confirmDelete(b)}',"fixed delete confirmation")
rep('.setNegativeButton("حذف الحجز"){_,_->db.deleteBooking(b.id);showApp()}','.setNegativeButton("حذف الحجز"){_,_->confirmDelete(b)}',"regular delete confirmation")
rep('it.teams.lowercase(Locale.getDefault()).contains(q)||it.date.contains(q)','it.teams.lowercase(Locale.getDefault()).contains(q)||it.note.lowercase(Locale.getDefault()).contains(q)||it.date.contains(q)',"search notes")
# Premium interactions: smooth scroll, tactile buttons, ripples, soft page transitions, glass cards.
rep('val sc=ScrollView(this).apply{isFillViewport=true;clipToPadding=false}','val sc=ScrollView(this).apply{isFillViewport=true;clipToPadding=false;isVerticalScrollBarEnabled=false;overScrollMode=View.OVER_SCROLL_NEVER;scrollBarFadeDuration=180}',"scroll polish")
rep('private fun card(title:String,sub:String,action:()->Unit){val v=LinearLayout(this).apply{orientation=1;background=panel();setPadding(dp(13),dp(8),dp(13),dp(8));',
'private fun card(title:String,sub:String,action:()->Unit){val v=LinearLayout(this).apply{orientation=1;background=panel();foreground=RippleDrawable(ColorStateList.valueOf(Color.argb(35,255,255,255)),null,GradientDrawable().apply{cornerRadius=dp(18).toFloat();setColor(Color.WHITE)});elevation=dp(2).toFloat();setPadding(dp(13),dp(8),dp(13),dp(8));',"card ripple")
rep('dateLabel(today),11f,Palette.white,true)','"${days[weekday(today)]} • ${dateLabel(today)}",11f,Palette.white,true)',"weekday date display")
rep('else Toast.makeText(this,"تعذر الحفظ: الوقت محجوز أو خارج مدة البطولة",Toast.LENGTH_LONG).show()','else AlertDialog.Builder(this).setTitle("الموعد غير متاح").setMessage("هذه الساعة محجوزة مسبقاً أو خارج مدة البطولة. اختر ساعة أخرى.").setPositiveButton("حسناً",null).show()',"conflict warning")
# Selection feedback and success/conflict micro-interactions.
rep('private var page="home";private var showMonth=false;', 'private var page="home";private var selectedHour=-1;private var showMonth=false;', "selected slot state")
rep('val isCurrent=isToday&&h==currentHour', 'val isCurrent=isToday&&h==currentHour;val isSelected=selectedHour==h', "selected slot state")
rep('if(isCurrent)Color.rgb(37,54,91) else if(available)', 'if(isCurrent||isSelected)Color.rgb(37,54,91) else if(available)', "selected slot fill")
rep('setStroke(dp(if(isCurrent)2 else 1),if(isCurrent)Palette.blue', 'setStroke(dp(if(isCurrent||isSelected)2 else 1),if(isCurrent||isSelected)Palette.blue', "selected slot border")
rep('hour(h)+(if(isCurrent) " • الآن" else "")','hour(h)+(if(isCurrent) " • الآن" else if(isSelected) " • محددة" else "")',"selected slot label")
rep('bookingDialog(null,h)},false),LinearLayout.LayoutParams(dp(76),dp(46)))', 'selectedHour=h;bookingDialog(null,h)},false),LinearLayout.LayoutParams(dp(76),dp(46)))', "slot tap selection")
rep('if(ok){dlg.dismiss();showApp()}else AlertDialog.Builder(this).setTitle("الموعد غير متاح")', 'if(ok){dlg.dismiss();Toast.makeText(this,"تم حفظ الحجز بنجاح",Toast.LENGTH_SHORT).show();showApp()}else{root.performHapticFeedback(android.view.HapticFeedbackConstants.REJECT);AlertDialog.Builder(this).setTitle("الموعد غير متاح")', "regular success and haptic")
rep('.setPositiveButton("حسناً",null).show()}\n   if(teams.text.isBlank())', '.setPositiveButton("حسناً",null).show()}}\n   if(teams.text.isBlank())', "conflict dialog close")
rep('if(ok){dlg.dismiss();showApp()}else Toast.makeText(this,"هذا اليوم والوقت محجوز مسبقاً",Toast.LENGTH_LONG).show()', 'if(ok){dlg.dismiss();Toast.makeText(this,"تم حفظ الاشتراك الثابت",Toast.LENGTH_SHORT).show();showApp()}else{root.performHapticFeedback(android.view.HapticFeedbackConstants.REJECT);AlertDialog.Builder(this).setTitle("تعارض في الاشتراك").setMessage("هذا اليوم والوقت يتعارضان مع حجز موجود. اختر موعداً آخر.").setPositiveButton("حسناً",null).show()}', "fixed success and haptic")

# Responsive layout and legible navigation polish (targeted UI-only fixes).
rep('heroActions.addView(btn("＋ حجز جديد",{page="bookings";showApp()},true),LinearLayout.LayoutParams(0,dp(49),1f).apply{marginEnd=dp(6);topMargin=dp(12)})',
'heroActions.addView(btn("＋ حجز جديد",{page="bookings";showApp()},true),LinearLayout.LayoutParams(0,dp(56),1f).apply{marginEnd=dp(6);topMargin=dp(12)})',"home primary button height")
rep('heroActions.addView(btn("حجز ثابت",{page="fixed";showApp()},false),LinearLayout.LayoutParams(0,dp(49),1f).apply{marginStart=dp(6);topMargin=dp(12)})',
'heroActions.addView(btn("حجز ثابت",{page="fixed";showApp()},false),LinearLayout.LayoutParams(0,dp(56),1f).apply{marginStart=dp(6);topMargin=dp(12)})',"home fixed button height")
rep('setPadding(dp(16),dp(15),dp(16),dp(25))','setPadding(dp(16),dp(15),dp(16),dp(30))',"home hero bottom breathing room")
rep('root.addView(nav(),LinearLayout.LayoutParams(-1,dp(64)))','root.addView(nav(),LinearLayout.LayoutParams(-1,dp(76)))',"bottom navigation safe height")
rep('setPadding(dp(5),dp(2),dp(5),dp(8));elevation=dp(8).toFloat()','setPadding(dp(5),dp(3),dp(5),dp(3));elevation=dp(8).toFloat()',"bottom navigation inner spacing")
rep('Triple("home","⌂","الرئيسية"),Triple("bookings","▦","الحجوزات"),Triple("tournaments","♜","البطولات"),Triple("more","⋯","المزيد")',
'Triple("home","⌂","الرئيسية"),Triple("bookings","▦","الحجوزات"),Triple("tournaments","♟","البطولات"),Triple("more","•••","المزيد")',"navigation icon glyphs")
rep('addView(txt(ico,19f,if(active)Palette.blue else Palette.muted,true))\n    addView(txt(label,9.5f,if(active)Palette.white else Palette.muted,true))',
'addView(txt(ico,22f,if(active)Color.rgb(112,170,255) else Color.rgb(190,204,225),true).apply{includeFontPadding=true;setPadding(dp(4),dp(2),dp(4),dp(1))})\n    addView(txt(label,11f,if(active)Palette.white else Color.rgb(190,204,225),true).apply{includeFontPadding=true;setPadding(dp(3),dp(3),dp(3),dp(5));maxLines=1})',"navigation icon and label legibility")
rep('val muted=Color.rgb(151,164,187)','val muted=Color.rgb(190,202,221)',"global secondary text contrast")

# Verify key features before allowing the build to continue.
for marker in ['ALTER TABLE bookings ADD COLUMN note','fun bookingsFor(date:String)','تاريخ بداية الاشتراك','إشغال اليوم','val isCurrent=isToday','private fun confirmDelete','welcomeScreen()','اختيار تاريخ','المواعيد القادمة','MotionEvent.ACTION_DOWN','content.animate()']:
 if marker not in s: raise SystemExit("Validation failed: "+marker)
p.write_text(s,encoding="utf-8")
print("Premium feature pack applied")

# Apply the approved product name to the Android launcher label and in-app welcome title.
for strings_file in Path("project").rglob("strings.xml"):
    content = strings_file.read_text(encoding="utf-8")
    content, count = re.subn(r'(<string\\s+name="app_name"[^>]*>).*?(</string>)', r'\\1GOAL X\\2', content, count=1, flags=re.S)
    if count:
        strings_file.write_text(content, encoding="utf-8")
for manifest in Path("project").rglob("AndroidManifest.xml"):
    content = manifest.read_text(encoding="utf-8")
    content = re.sub(r'(android:label=")(?!@string/app_name)[^"]*(")', r'\\1GOAL X\\2', content, count=1)
    manifest.write_text(content, encoding="utf-8")

