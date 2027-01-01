package org.psalmprax.bibleinmotion;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.AssetFileDescriptor;
import android.content.res.Configuration;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.graphics.BitmapFactory;
import android.media.MediaPlayer;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import android.text.TextWatcher;
import android.text.Editable;
import android.view.Gravity;
import android.view.SurfaceHolder;
import android.view.SurfaceView;
import android.view.View;
import android.util.Log;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.widget.*;
import java.util.*;
import java.util.concurrent.*;

/** Native-first, offline book reader and genuine MediaPlayer cinema. */
public class NativeActivity extends Activity {
    private static final int BG=0xff0a121b,PANEL=0xff182532,PANEL2=0xff223443,INK=0xfff9f2e4,MUTED=0xffaebdcc,GOLD=0xffffd18a;
    private List<NativeFilms.Film> films=Collections.emptyList();
    private NativeFilms.Film currentFilm;
    private SharedPreferences prefs;
    private NativeBible bible;
    private LinearLayout root,body,nav;
    private ScrollView readerScroll;
    private LinearLayout verseRows;
    private List<String> verses=Collections.emptyList();
    private NativeBible.Book book;
    private int chapter=1,selected=1,renderId=0;
    private String page="home";
    private boolean foreground,readingVoice,seeked,filmPlaying,filmReady;
    private long scrollSuppressUntil=0;
    private Runnable settleScroll;
    private TextToSpeech tts;
    private Voice offlineVoice;
    private int voiceToken=0;
    private final Handler ui=new Handler(Looper.getMainLooper());
    private ExecutorService worker=Executors.newSingleThreadExecutor();
    private Button voiceButton,filmToggle;
    private SeekBar filmSeek;
    private TextView filmTime,filmStatus,readerTitle;
    private SurfaceView surface;
    private MediaPlayer player;
    private int filmPosition=0,filmLength=0,filmGeneration=0;
    private boolean filmResumeAtReady=false;
    private final Runnable tick=new Runnable(){public void run(){if(player!=null&&filmReady&&page.equals("player")){
        try{int p=player.getCurrentPosition();if(!seeked)filmSeek.setProgress(p);filmTime.setText(clock(p)+" / "+clock(filmLength));updateFilmCue(p);if(filmPlaying)prefs.edit().putInt(positionKey(),p).apply();}catch(RuntimeException ignored){}
        ui.postDelayed(this,250);
    }}};
    @Override public void onCreate(Bundle saved){
        super.onCreate(saved);prefs=getSharedPreferences("native-reading-r14",MODE_PRIVATE);
        try{bible=new NativeBible(getAssets());book=bible.book(prefs.getString("book","gen"));chapter=Math.min(book.chapters,Math.max(1,prefs.getInt("chapter",1)));selected=Math.max(1,prefs.getInt("verse",1));}
        catch(Exception e){Toast.makeText(this,"Native reader unavailable. Full library remains available.",Toast.LENGTH_LONG).show();}
        try{films=NativeFilms.read(getAssets().open("web/native-film-index.json"));if(!films.isEmpty())currentFilm=films.get(0);}catch(Exception e){Toast.makeText(this,"Film index unavailable",Toast.LENGTH_SHORT).show();}
        setTitle("Bible in Motion R16");showHome();
    }
    private int dp(float x){return Math.round(x*getResources().getDisplayMetrics().density);}
    private LinearLayout col(){LinearLayout l=new LinearLayout(this);l.setOrientation(LinearLayout.VERTICAL);return l;}
    private LinearLayout row(){LinearLayout l=new LinearLayout(this);l.setOrientation(LinearLayout.HORIZONTAL);l.setGravity(Gravity.CENTER_VERTICAL);return l;}
    private GradientDrawable box(int color,float radius){GradientDrawable d=new GradientDrawable();d.setColor(color);d.setCornerRadius(dp(radius));return d;}
    private TextView text(String s,float size,int color,boolean serif){
        TextView t=new TextView(this);t.setText(s);t.setTextSize(size);t.setTextColor(color);t.setTypeface(Typeface.create(serif?"serif":"sans-serif",Typeface.NORMAL));t.setIncludeFontPadding(true);return t;
    }
    private TextView heading(String s,float size){TextView t=text(s,size,INK,true);t.setTypeface(Typeface.create("serif",Typeface.BOLD));return t;}
    private Button button(String s,boolean solid,Runnable r){
        Button b=new Button(this);b.setText(s);b.setTextColor(solid?BG:INK);b.setTextSize(15);b.setAllCaps(false);b.setTypeface(Typeface.create("sans-serif-medium",Typeface.NORMAL));b.setMinHeight(dp(48));b.setPadding(dp(14),dp(8),dp(14),dp(8));b.setBackground(box(solid?GOLD:PANEL2,16));b.setOnClickListener(v->r.run());return b;
    }
    private void add(LinearLayout l,View v,int h,int margin){LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(-1,h<0?h:dp(h));p.topMargin=dp(margin);l.addView(v,p);}
    private void pair(LinearLayout l,View a,View b){LinearLayout r=row();LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,-2,1);p.setMargins(0,0,dp(6),0);r.addView(a,p);r.addView(b,new LinearLayout.LayoutParams(0,-2,1));add(l,r,-2,10);}
    private void base(String mode){
        releaseFilm();stopVoice();if(settleScroll!=null)ui.removeCallbacks(settleScroll);renderId++;page=mode;root=col();root.setBackgroundColor(BG);
        // Native system status/navigation bars remain standard and distinct from content.
        getWindow().getDecorView().setSystemUiVisibility(0);getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        body=col();root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
        nav=row();nav.setPadding(dp(8),dp(6),dp(8),dp(8));nav.setBackgroundColor(PANEL);
        for(String item:new String[]{"Home","Read","Films","Explore"}){
            boolean active=item.equals("Home")&&mode.equals("home")||item.equals("Read")&&(mode.equals("books")||mode.equals("chapters")||mode.equals("reader"))||item.equals("Films")&&(mode.equals("films")||mode.equals("player"));
            Button b=button(item,active,()->{switch(item){case "Home":showHome();break;case "Read":if(bible!=null)showBooks();else explore();break;case "Films":showFilms();break;default:explore();}});
            b.setTextSize(13);b.setPadding(dp(5),dp(6),dp(5),dp(6));LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,dp(48),1);p.setMargins(dp(2),0,dp(2),0);nav.addView(b,p);
        }
        root.addView(nav,new LinearLayout.LayoutParams(-1,-2));setContentView(root);
    }
    private LinearLayout scrollBody(){
        ScrollView s=new ScrollView(this);s.setFillViewport(false);s.setClipToPadding(false);s.setPadding(dp(20),dp(15),dp(20),dp(22));
        LinearLayout l=col();s.addView(l,new ScrollView.LayoutParams(-1,-2));body.addView(s,new LinearLayout.LayoutParams(-1,-1));return l;
    }
    private void title(LinearLayout l,String eyebrow,String heading,String desc){
        add(l,text(eyebrow,12,GOLD,false),-2,0);add(l,heading(heading,34),-2,4);if(desc!=null)add(l,text(desc,15,MUTED,false),-2,7);
    }
    private boolean filmExists(NativeFilms.Film f){if(f==null)return false;try(AssetFileDescriptor fd=getAssets().openFd(f.video)){return fd.getLength()>0;}catch(Exception e){return false;}}
    private String positionKey(){return currentFilm==null?"film_position":currentFilm.positionKey();}
    private ImageView poster(NativeFilms.Film f){
        ImageView i=new ImageView(this);i.setScaleType(ImageView.ScaleType.CENTER_CROP);i.setBackground(box(PANEL2,20));i.setClipToOutline(true);
        try(java.io.InputStream in=getAssets().open(f.poster)){i.setImageBitmap(BitmapFactory.decodeStream(in));}catch(Exception ignored){}
        i.setContentDescription(f.title+" poster");return i;
    }
    private String resumeName(){return book==null?"Genesis 1":book.name+" "+chapter+":"+selected;}
    private void showHome(){
        base("home");LinearLayout l=scrollBody();title(l,"BIBLE IN MOTION  ·  OFFLINE","Scripture, alive.", "Read the King James Bible or watch a cinematic interpretation. Your place stays on this device.");
        NativeFilms.Film featured=films.isEmpty()?null:films.get(0);
        if(featured!=null){
            LinearLayout hero=col();hero.setBackground(box(PANEL,22));hero.setPadding(dp(12),dp(12),dp(12),dp(14));
            add(hero,poster(featured),200,0);add(hero,text("FEATURED ORIGINAL FILM",11,GOLD,false),-2,10);add(hero,heading(featured.title,27),-2,1);
            add(hero,text(featured.reference+"  •  "+featured.kind,14,MUTED,false),-2,3);
            Button play=button(filmExists(featured)?"▶  Watch film":"Film not included",true,()->showPlayer(featured));play.setEnabled(filmExists(featured));add(hero,play,-2,12);add(l,hero,-2,18);
            if(films.size()>1)add(l,button("See all cinematic films",false,this::showFilms),-2,10);
        }
        if(bible!=null){add(l,button("Continue reading  ·  "+resumeName(),true,()->showReader(book,chapter,selected)),-2,16);
            pair(l,button("All 66 books",false,this::showBooks),button("Saved verses",false,this::showSaved));}
        add(l,button("Browse all 565 cinematic scenes",true,this::exploreCinema),-2,13);
        add(l,button("Translations, stories & tools",false,this::explore),-2,10);
        add(l,text("KJV reader and film are native components. Explore retains the full animated Bible, translations, notes, plans and recording tools.",13,MUTED,false),-2,16);
    }
    private void explore(){openExplorer(false);}
    private void exploreCinema(){openExplorer(true);}
    private void openExplorer(boolean cine){stopVoice();releaseFilm();startActivity(new Intent(this,MainActivity.class).putExtra("open_cinema",cine));}
    private void showFilms(){
        base("films");LinearLayout l=scrollBody();title(l,"CINEMA","Films","Watch the directed Genesis 1 film, two shorter land studies, or browse all 565 cinematic scenes. All are bundled for offline playback.");
        for(NativeFilms.Film f:films){
            LinearLayout card=col();card.setPadding(dp(12),dp(12),dp(12),dp(14));card.setBackground(box(PANEL,20));
            add(card,poster(f),180,0);add(card,heading(f.title,25),-2,8);add(card,text(f.reference+" · "+f.kind,14,MUTED,false),-2,4);
            int p=prefs.getInt(f.positionKey(),0);
            Button play=button(p>1000?"▶  Resume film":"▶  Watch film",true,()->showPlayer(f));play.setEnabled(filmExists(f));add(card,play,-2,12);add(l,card,-2,18);
        }
        if(bible!=null)add(l,button("Read Genesis 1",false,()->showReader(bible.book("gen"),1,1)),-2,15);
        add(l,button("Browse all 565 cinematic scenes",true,this::exploreCinema),-2,10);
    }
    private void showBooks(){
        if(bible==null){explore();return;}
        base("books");LinearLayout l=scrollBody();title(l,"READ  ·  KING JAMES VERSION","Choose a book",null);
        EditText search=new EditText(this);search.setTextColor(INK);search.setHintTextColor(MUTED);search.setSingleLine(true);search.setTextSize(16);search.setHint("Search 66 books");search.setPadding(dp(14),dp(8),dp(14),dp(8));search.setBackground(box(PANEL,16));add(l,search,52,15);
        LinearLayout items=col();add(l,items,-2,10);
        Runnable list=()->{items.removeAllViews();String q=search.getText().toString().trim().toLowerCase(Locale.ROOT);
            for(int j=0;j<bible.books.size();j++){NativeBible.Book b=bible.books.get(j);if(!b.name.toLowerCase(Locale.ROOT).contains(q))continue;
                if(q.isEmpty()&&(j==0||j==39))add(items,text(j==0?"OLD TESTAMENT":"NEW TESTAMENT",12,GOLD,false),-2,10);
                Button c=button(b.name+"  ·  "+b.chapters+" chapters",false,()->showChapters(b));c.setGravity(Gravity.START|Gravity.CENTER_VERTICAL);add(items,c,-2,5);
            }};
        search.addTextChangedListener(new TextWatcher(){public void beforeTextChanged(CharSequence s,int a,int c,int f){}public void onTextChanged(CharSequence s,int a,int before,int count){list.run();}public void afterTextChanged(Editable e){}});
        list.run();
    }
    private void showChapters(NativeBible.Book b){
        base("chapters");LinearLayout l=scrollBody();title(l,"KING JAMES VERSION",b.name,b.chapters+" chapters");
        add(l,button("‹  All books",false,this::showBooks),-2,12);
        int cols=getResources().getConfiguration().screenWidthDp>=600?8:5;
        LinearLayout line=null;
        for(int i=1;i<=b.chapters;i++){final int c=i;if((i-1)%cols==0){line=row();add(l,line,-2,7);}
            Button v=button(String.valueOf(i),b.id.equals(book.id)&&i==chapter,()->showReader(b,c,1));LinearLayout.LayoutParams q=new LinearLayout.LayoutParams(0,dp(50),1);q.setMargins(dp(3),0,dp(3),0);line.addView(v,q);
        }
    }
    private String verseKey(int v){return book.id+"."+chapter+"."+v;}
    private Set<String> saved(){return new HashSet<>(prefs.getStringSet("saved",Collections.emptySet()));}
    private void toggleSave(int n){
        Set<String> set=saved();boolean was=set.remove(verseKey(n));if(!was)set.add(verseKey(n));prefs.edit().putStringSet("saved",set).apply();
        Toast.makeText(this,was?"Verse removed":"Verse saved",Toast.LENGTH_SHORT).show();highlight(n,false);
    }
    private void showSaved(){
        base("saved");LinearLayout l=scrollBody();title(l,"MY BIBLE","Saved verses","Saved locally in this native reader.");
        List<String> list=new ArrayList<>(saved());Collections.sort(list);if(list.isEmpty())add(l,text("Long-press a verse in the reader to save or share it.",16,MUTED,false),-2,18);
        for(String k:list){String[] p=k.split("\\.");if(p.length!=3)continue;
            try{NativeBible.Book b=bible.book(p[0]);int c=Integer.parseInt(p[1]),v=Integer.parseInt(p[2]);add(l,button(b.name+" "+c+":"+v,false,()->showReader(b,c,v)),-2,8);}catch(RuntimeException ignored){}
        }
    }
    private void persist(){if(book!=null)prefs.edit().putString("book",book.id).putInt("chapter",chapter).putInt("verse",selected).apply();}
    private void showReader(NativeBible.Book b,int c,int verse){
        if(bible==null)return;book=b;chapter=c;selected=Math.max(1,verse);verses=Collections.emptyList();persist();base("reader");
        LinearLayout header=col();header.setPadding(dp(16),dp(10),dp(16),dp(9));header.setBackgroundColor(PANEL);
        TextView label=text("KING JAMES VERSION  ·  OFFLINE",11,GOLD,false);add(header,label,-2,0);
        readerTitle=heading(b.name+" "+c,30);add(header,readerTitle,-2,1);
        LinearLayout controls=row();Button prev=button("‹",false,()->move(-1));prev.setContentDescription("Previous chapter");
        Button chapters=button("Chapter",false,()->showChapters(book));voiceButton=button("Read aloud",true,this::toggleVoice);
        Button next=button("›",false,()->move(1));next.setContentDescription("Next chapter");
        for(Button v:new Button[]{prev,chapters,voiceButton,next}){LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,-2,v==voiceButton?1.7f:v==chapters?1.4f:.65f);p.setMargins(dp(2),0,dp(2),0);v.setTextSize(13);v.setPadding(dp(5),dp(5),dp(5),dp(5));controls.addView(v,p);}
        add(header,controls,-2,6);body.addView(header,new LinearLayout.LayoutParams(-1,-2));
        if(b.id.equals("gen")&&c==1&&!films.isEmpty()){
            Button film=button("▶  Watch Genesis 1",false,this::showFilms);film.setTextSize(14);add(header,film,-2,8);
        }
        readerScroll=new ScrollView(this);readerScroll.setPadding(dp(16),dp(10),dp(16),dp(14));readerScroll.setClipToPadding(false);verseRows=col();readerScroll.addView(verseRows,new ScrollView.LayoutParams(-1,-2));body.addView(readerScroll,new LinearLayout.LayoutParams(-1,0,1));
        TextView loading=text("Opening scripture…",18,MUTED,true);add(verseRows,loading,-2,15);
        int token=renderId;worker.submit(()->{try{List<String> data=bible.chapter(b,c);ui.post(()->{if(token==renderId&&page.equals("reader"))fillVerses(data);});}catch(Exception e){ui.post(()->{if(token==renderId)loading.setText("This chapter could not be opened.");});}});
    }
    private void fillVerses(List<String> data){
        verses=data;verseRows.removeAllViews();float sz=prefs.getFloat("font",21);
        LinearLayout sizes=row();Button minus=button("A−",false,()->{prefs.edit().putFloat("font",Math.max(17,prefs.getFloat("font",21)-2)).apply();fillVerses(verses);});Button plus=button("A+",false,()->{prefs.edit().putFloat("font",Math.min(32,prefs.getFloat("font",21)+2)).apply();fillVerses(verses);});
        sizes.addView(minus,new LinearLayout.LayoutParams(0,dp(46),1));sizes.addView(plus,new LinearLayout.LayoutParams(0,dp(46),1));add(verseRows,sizes,-2,0);
        for(int j=0;j<data.size();j++){int n=j+1;TextView v=text(n+"   "+data.get(j),sz,INK,true);v.setLineSpacing(dp(4),1.12f);v.setPadding(dp(14),dp(12),dp(14),dp(12));v.setTag(n);
            v.setOnClickListener(w->highlight(n,false));v.setOnLongClickListener(w->{highlight(n,false);PopupMenu m=new PopupMenu(this,v);m.getMenu().add(saved().contains(verseKey(n))?"Remove saved verse":"Save verse");m.getMenu().add("Share verse");
                m.setOnMenuItemClickListener(item->{if(item.getTitle().toString().contains("Share"))share(n);else toggleSave(n);return true;});m.show();return true;});
            add(verseRows,v,-2,5);
        }
        selected=NativeBible.clampVerse(selected,data.size());highlight(selected,true);
        readerScroll.setOnScrollChangeListener((w,x,y,oldX,oldY)->{if(readingVoice||System.currentTimeMillis()<scrollSuppressUntil)return;if(settleScroll!=null)ui.removeCallbacks(settleScroll);int token=renderId;settleScroll=()->{if(token!=renderId||!page.equals("reader")||readingVoice)return;int n=selected,mid=readerScroll.getScrollY()+dp(60);for(int i=1;i<verseRows.getChildCount();i++){View vv=verseRows.getChildAt(i);if(vv.getBottom()>mid){n=(int)vv.getTag();break;}}if(n!=selected)highlight(n,false);};ui.postDelayed(settleScroll,300);});
    }
    private void highlight(int v,boolean scroll){
        if(verseRows==null||verses.isEmpty())return;
        selected=Math.max(1,Math.min(v,verses.size()));persist();
        readerTitle.setText(book.name+" "+chapter+":"+selected);
        Set<String> marks=saved();View current=null;
        for(int i=1;i<verseRows.getChildCount();i++){TextView t=(TextView)verseRows.getChildAt(i);int n=(int)t.getTag();
            t.setText((marks.contains(verseKey(n))?"★ ":"")+n+"   "+verses.get(n-1));t.setBackground(box(n==selected?PANEL2:BG,12));if(n==selected)current=t;}
        if(scroll&&current!=null){scrollSuppressUntil=System.currentTimeMillis()+900;View target=current;readerScroll.post(()->readerScroll.smoothScrollTo(0,target.getTop()));}
    }
    private void move(int delta){
        NativeBible.Passage next=bible.adjacent(book,chapter,delta);if(next!=null)showReader(next.book,next.chapter,1);
    }
    private void share(int n){String t=verses.get(n-1)+"\n"+book.name+" "+chapter+":"+n+" (KJV)";
        startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT,t),"Share Scripture"));}
    private void toggleVoice(){
        if(readingVoice){stopVoice();return;}
        if(verses.isEmpty())return;readingVoice=true;voiceButton.setText("Stop");
        if(tts==null){
            final int t=++voiceToken;tts=new TextToSpeech(this,result->ui.post(()->{
                if(result!=TextToSpeech.SUCCESS||tts==null){voiceUnavailable();return;}
                try{for(Voice v:tts.getVoices())if(!v.isNetworkConnectionRequired()&&v.getLocale().getLanguage().equals("en")&&(v.getFeatures()==null||!v.getFeatures().contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED))){offlineVoice=v;break;}}
                catch(RuntimeException ignored){}
                if(offlineVoice==null){voiceUnavailable();return;}
                tts.setVoice(offlineVoice);tts.setSpeechRate(.92f);tts.setOnUtteranceProgressListener(new UtteranceProgressListener(){
                    @Override public void onStart(String id){}
                    @Override public void onDone(String id){ui.post(()->{if(readingVoice&&id.equals(String.valueOf(voiceToken))&&page.equals("reader")&&foreground&&selected<verses.size()){highlight(selected+1,true);speakVerse();}else if(id.equals(String.valueOf(voiceToken)))stopVoice();});}
                    @Override public void onError(String id){ui.post(()->{if(id.equals(String.valueOf(voiceToken)))voiceUnavailable();});}
                });
                if(t==voiceToken&&readingVoice&&foreground&&page.equals("reader"))speakVerse();
            }));
        }else if(offlineVoice!=null)speakVerse();else voiceUnavailable();
    }
    private void speakVerse(){if(tts==null||!readingVoice||verses.isEmpty())return;int id=++voiceToken;
        if(tts.speak(verses.get(selected-1),TextToSpeech.QUEUE_FLUSH,null,String.valueOf(id))==TextToSpeech.ERROR)voiceUnavailable();}
    private void voiceUnavailable(){stopVoice();Toast.makeText(this,"No installed offline English voice is available. You can still read the text.",Toast.LENGTH_LONG).show();}
    private void stopVoice(){readingVoice=false;voiceToken++;if(tts!=null)try{tts.stop();}catch(RuntimeException ignored){}if(voiceButton!=null)voiceButton.setText("Read aloud");}
    private static String clock(int ms){int s=Math.max(0,ms/1000);return String.format(Locale.ROOT,"%d:%02d",s/60,s%60);}
    private void showPlayer(NativeFilms.Film selectedFilm){releaseFilm();currentFilm=selectedFilm;showPlayer(true);}
    private void showPlayer(boolean autoplay){
        if(!filmExists(currentFilm)){Toast.makeText(this,"Film unavailable",Toast.LENGTH_SHORT).show();return;}
        base("player");nav.setVisibility(View.GONE);immersive();getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        body.setPadding(dp(12),dp(10),dp(12),dp(12));LinearLayout top=row();
        Button close=button("‹ Films",false,this::showFilms);top.addView(close,new LinearLayout.LayoutParams(-2,-2));
        TextView name=heading(currentFilm.title,23);name.setGravity(Gravity.END|Gravity.CENTER_VERTICAL);top.addView(name,new LinearLayout.LayoutParams(0,-2,1));add(body,top,-2,0);
        filmStatus=text(currentFilm.reference+" · Loading offline film",14,MUTED,false);add(body,filmStatus,-2,4);
        FrameLayout screen=new FrameLayout(this);screen.setBackgroundColor(Color.BLACK);body.addView(screen,new LinearLayout.LayoutParams(-1,0,1));
        surface=new SurfaceView(this);screen.addView(surface,new FrameLayout.LayoutParams(-1,-1,Gravity.CENTER));
        filmSeek=new SeekBar(this);filmSeek.setContentDescription("Film progress");filmSeek.setPadding(dp(10),0,dp(10),0);add(body,filmSeek,46,5);
        filmTime=text("0:00 / 0:00",13,MUTED,false);filmTime.setGravity(Gravity.CENTER);add(body,filmTime,-2,0);
        LinearLayout controls=row();Button restart=button("Start over",false,()->{if(player!=null&&filmReady){try{player.seekTo(0);prefs.edit().putInt(positionKey(),0).apply();startFilm();}catch(RuntimeException ignored){}}});
        filmToggle=button("▶ Play",true,this::toggleFilm);Button read=button("Scripture",false,()->{if(bible!=null)showReader(bible.book("gen"),1,currentFilm.verseAt(activeFilmMs()));else explore();});
        for(Button x:new Button[]{restart,filmToggle,read}){LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,dp(54),1);p.setMargins(dp(3),0,dp(3),0);controls.addView(x,p);}add(body,controls,-2,8);
        filmPosition=prefs.getInt(positionKey(),0);filmResumeAtReady=autoplay;filmToggle.setEnabled(false);filmSeek.setEnabled(false);
        filmSeek.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener(){
            @Override public void onProgressChanged(SeekBar s,int progress,boolean user){if(user){filmTime.setText(clock(progress)+" / "+clock(filmLength));updateFilmCue(progress);}}
            @Override public void onStartTrackingTouch(SeekBar s){seeked=true;}
            @Override public void onStopTrackingTouch(SeekBar s){seeked=false;if(player!=null&&filmReady){try{player.seekTo(s.getProgress());prefs.edit().putInt(positionKey(),s.getProgress()).apply();}catch(RuntimeException ignored){}}}
        });
        int token=filmGeneration;surface.getHolder().addCallback(new SurfaceHolder.Callback(){
            @Override public void surfaceCreated(SurfaceHolder h){if(token==filmGeneration&&page.equals("player"))openFilm(h,screen);}
            @Override public void surfaceChanged(SurfaceHolder h,int f,int w,int he){}
            @Override public void surfaceDestroyed(SurfaceHolder h){if(token==filmGeneration){saveFilmPosition();closePlayer();}}
        });
        // The text is visible and the play button stays disabled until the decoder is ready.
    }
    private void openFilm(SurfaceHolder holder,FrameLayout screen){
        closePlayer();try{MediaPlayer m=new MediaPlayer();player=m;
            try(AssetFileDescriptor fd=getAssets().openFd(currentFilm.video)){m.setDataSource(fd.getFileDescriptor(),fd.getStartOffset(),fd.getLength());}
            m.setDisplay(holder);
            m.setOnPreparedListener(x->{if(player!=x||!page.equals("player"))return;
                filmReady=true;filmLength=x.getDuration();filmSeek.setMax(filmLength);filmSeek.setEnabled(true);filmToggle.setEnabled(true);
                int restore=Math.min(filmPosition,Math.max(0,filmLength-500));if(restore>0)x.seekTo(restore);
                filmSeek.setProgress(restore);filmTime.setText(clock(restore)+" / "+clock(filmLength));updateFilmCue(restore);
                int vw=x.getVideoWidth(),vh=x.getVideoHeight();screen.post(()->{if(surface!=null&&vw>0&&vh>0&&screen.getWidth()>0&&screen.getHeight()>0){
                    float scale=Math.min(screen.getWidth()/(float)vw,screen.getHeight()/(float)vh);surface.setLayoutParams(new FrameLayout.LayoutParams(Math.max(1,Math.round(vw*scale)),Math.max(1,Math.round(vh*scale)),Gravity.CENTER));}});
                ui.removeCallbacks(tick);ui.post(tick);if(filmResumeAtReady){filmResumeAtReady=false;startFilm();}
            });
            m.setOnCompletionListener(x->{if(player==x){filmPlaying=false;filmToggle.setText("▶ Replay");filmSeek.setProgress(0);filmTime.setText("0:00 / "+clock(filmLength));updateFilmCue(0);prefs.edit().putInt(positionKey(),0).apply();}});
            m.setOnErrorListener((x,a,b)->{if(player==x){closePlayer();filmStatus.setText("This device could not decode the bundled film.");filmToggle.setEnabled(false);}return true;});
            m.prepareAsync();
        }catch(Exception e){closePlayer();filmStatus.setText("Could not open the offline film.");filmToggle.setEnabled(false);}
    }
    private int activeFilmMs(){try{return player!=null&&filmReady?player.getCurrentPosition():filmPosition;}catch(RuntimeException ignored){return filmPosition;}}
    private void updateFilmCue(int ms){if(currentFilm!=null&&filmStatus!=null){String label=currentFilm.statusAt(ms);if(!label.contentEquals(filmStatus.getText()))filmStatus.setText(label);}}
    private void saveFilmPosition(){if(player!=null&&filmReady)try{int p=player.getCurrentPosition();if(p>=filmLength-300&&!filmPlaying)p=0;filmPosition=p;prefs.edit().putInt(positionKey(),p).apply();}catch(RuntimeException ignored){}}
    private void immersive(){getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_FULLSCREEN);}
    @Override public void onWindowFocusChanged(boolean focused){super.onWindowFocusChanged(focused);if(focused&&page.equals("player"))immersive();}
    private void startFilm(){if(player==null||!filmReady||!foreground)return;try{if(player.getCurrentPosition()>=filmLength-300)player.seekTo(0);player.start();filmPlaying=true;filmToggle.setText("Ⅱ Pause");getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);}catch(RuntimeException ignored){}}
    private void pauseFilm(){if(player!=null&&filmReady)try{if(player.isPlaying())player.pause();filmPlaying=false;saveFilmPosition();if(filmToggle!=null)filmToggle.setText("▶ Play");}catch(RuntimeException ignored){}}
    private void toggleFilm(){if(filmPlaying)pauseFilm();else startFilm();}
    private void closePlayer(){ui.removeCallbacks(tick);filmReady=false;filmPlaying=false;if(player!=null){try{player.release();}catch(RuntimeException ignored){}player=null;}}
    private void releaseFilm(){saveFilmPosition();filmGeneration++;closePlayer();surface=null;filmSeek=null;filmToggle=null;filmStatus=null;}
    @Override protected void onResume(){Log.i("BibleOfflineWeb","lifecycle_native_resume_begin");super.onResume();foreground=true;Log.i("BibleOfflineWeb","lifecycle_native_resume_end");}
    @Override protected void onPause(){Log.i("BibleOfflineWeb","lifecycle_native_pause_begin");foreground=false;stopVoice();pauseFilm();super.onPause();Log.i("BibleOfflineWeb","lifecycle_native_pause_end");}
    @Override protected void onDestroy(){Log.i("BibleOfflineWeb","lifecycle_native_destroy_begin");releaseFilm();stopVoice();if(tts!=null){tts.shutdown();tts=null;}worker.shutdownNow();super.onDestroy();Log.i("BibleOfflineWeb","lifecycle_native_destroy_end");}
    @Override public void onBackPressed(){switch(page){
        case "player":showFilms();break;
        case "reader":showChapters(book);break;
        case "chapters":showBooks();break;
        case "books":case "films":case "saved":showHome();break;
        default:super.onBackPressed();
    }}
    @Override public void onConfigurationChanged(Configuration c){super.onConfigurationChanged(c);String p=page;if(p.equals("player")){boolean wasPlaying=filmPlaying;saveFilmPosition();showPlayer(wasPlaying);}else if(p.equals("reader"))showReader(book,chapter,selected);else if(p.equals("chapters"))showChapters(book);else if(p.equals("films"))showFilms();else if(p.equals("books"))showBooks();else if(p.equals("saved"))showSaved();else showHome();}
}
