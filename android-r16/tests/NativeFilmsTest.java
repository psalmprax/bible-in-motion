package org.psalmprax.bibleinmotion;
import java.nio.file.*;import java.util.*;import java.io.*;
final class NativeFilmsTest{
 static int checks=0;
 static void check(boolean b,String m){checks++;if(!b)throw new AssertionError(m);}
 static void invalid(Runnable r){try{r.run();throw new AssertionError("bad metadata accepted");}catch(IllegalArgumentException ex){checks++;}}
 public static void main(String[] args)throws Exception{
  List<NativeFilms.Film> f=NativeFilms.read(Files.newInputStream(Paths.get(args[0])));check(f.size()==3,"3 films");NativeFilms.Film a=f.get(0),b=f.get(1),c=f.get(2);
  check(a.id.equals("genesis-creation-r15")&&a.cues.size()==10&&a.durationMs==39000,"featured complete sequence");check(a.kind.contains("not full 3D"),"honest matte scope");check(b.id.endsWith("-matte")&&c.kind.contains("Blender 3D"),"old matte and 3D retained");check(b.verseAt(0)==9&&c.verseAt(900)==9,"old verse routes");
  int[] verses={1,2,3,6,9,11,16,20,27,31};for(int i=0;i<a.cues.size();i++){NativeFilms.Cue q=a.cues.get(i);check(q.verse==verses[i],"exact verse cue");check(a.cueAt(q.startMs)==q,"start boundary");check(a.cueAt(q.endMs-1)==q,"end boundary");check(a.verseAt(q.startMs)==verses[i],"scripture route");if(i>0)check(a.cueAt(q.startMs-1)==a.cues.get(i-1),"preceding boundary");}
  check(a.verseAt(-1)==1&&a.verseAt(999999)==31,"seek bounds clamp");check(a.statusAt(a.cues.get(2).startMs).contains("Let there be light"),"dynamic caption");check(!a.positionKey().equals(b.positionKey())&&!b.positionKey().equals(c.positionKey()),"distinct resume keys");check(a.video.equals("web/films/genesis-creation-r15.mp4")&&a.poster.equals("web/films/genesis-creation-r15.webp"),"safe paths");
  invalid(()->new NativeFilms.Film("../outside","bad","bad","bad"));invalid(()->new NativeFilms.Cue(1,1,1,"x","Genesis 1:1"));invalid(()->new NativeFilms.Cue(0,10,90,"x","Genesis 1:90"));invalid(()->new NativeFilms.Film("genesis-creation-r15","x","x","x",1,500,Collections.emptyList()));invalid(()->new NativeFilms.Film("genesis-creation-r15","x","x","x",1,500,Arrays.asList(new NativeFilms.Cue(0,150,1,"x","Genesis 1:1"),new NativeFilms.Cue(200,500,2,"y","Genesis 1:2"))));
  System.out.println("PASS "+checks+" native film cue/catalogue cases (JVM, no Android device)");
 }
}
