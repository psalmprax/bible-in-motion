package org.psalmprax.bibleinmotion;
import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
import org.json.*;

/** Explicit safe offline film IDs and exact verified chapter cue boundaries. */
final class NativeFilms {
    static final class Cue {
        final int startMs,endMs,verse; final String label,reference;
        Cue(int s,int e,int v,String l,String r){
            if(s<0||e<=s||v<1||v>31||l==null||l.trim().isEmpty()||!r.equals("Genesis 1:"+v))throw new IllegalArgumentException("Invalid film cue");
            startMs=s;endMs=e;verse=v;label=l;reference=r;
        }
        String status(){return reference+" · "+label;}
    }
    static final class Film {
        final String id,title,kind,reference,video,poster;
        final int startVerse,durationMs; final List<Cue> cues;
        Film(String i,String t,String k,String r){this(i,t,k,r,9,0,Collections.emptyList());}
        Film(String i,String t,String k,String r,int verse,int duration,List<Cue> q){
            if(!i.matches("(?:genesis-land-r14(?:-matte)?|genesis-creation-r15)"))throw new IllegalArgumentException("Invalid film key");
            if(verse<1||verse>31||duration<0||duration>300000)throw new IllegalArgumentException("Invalid film metadata");
            if(!q.isEmpty()){
                int next=0;for(Cue c:q){if(c.startMs!=next||c.endMs>duration)throw new IllegalArgumentException("Noncontiguous cue sheet");next=c.endMs;}
                if(next!=duration||q.get(0).verse!=verse)throw new IllegalArgumentException("Incomplete cue sheet");
            }else if(i.equals("genesis-creation-r15"))throw new IllegalArgumentException("Genesis sequence requires cue sheet");
            id=i;title=t;kind=k;reference=r;startVerse=verse;durationMs=duration;cues=Collections.unmodifiableList(new ArrayList<>(q));
            video="web/films/"+i+".mp4";poster="web/films/"+i+".webp";
        }
        String positionKey(){return "film_position_"+id;}
        Cue cueAt(int ms){
            if(cues.isEmpty())return null;int t=Math.max(0,Math.min(ms,durationMs-1)),lo=0,hi=cues.size()-1;
            while(lo<hi){int m=(lo+hi+1)/2;if(cues.get(m).startMs<=t)lo=m;else hi=m-1;}return cues.get(lo);
        }
        int verseAt(int ms){Cue c=cueAt(ms);return c==null?startVerse:c.verse;}
        String statusAt(int ms){Cue c=cueAt(ms);return c==null?reference+" · "+kind:c.status();}
    }
    static List<Film> read(InputStream input)throws Exception{
        List<Film> result=new ArrayList<>();Set<String> ids=new HashSet<>();
        try(InputStream in=input;ByteArrayOutputStream o=new ByteArrayOutputStream()){
            byte[] buf=new byte[4096];int n;while((n=in.read(buf))!=-1){if(o.size()+n>100000)throw new IOException("Film index too large");o.write(buf,0,n);}
            JSONArray arr=new JSONArray(new String(o.toByteArray(),StandardCharsets.UTF_8));
            for(int i=0;i<arr.length();i++){JSONObject j=arr.getJSONObject(i);List<Cue> cues=new ArrayList<>();JSONArray qa=j.optJSONArray("cues");if(qa!=null)for(int z=0;z<qa.length();z++){JSONObject c=qa.getJSONObject(z);cues.add(new Cue(c.getInt("startMs"),c.getInt("endMs"),c.getInt("verse"),c.getString("label"),c.getString("reference")));}
                Film f=new Film(j.getString("id"),j.getString("title"),j.getString("kind"),j.getString("reference"),j.optInt("startVerse",9),j.optInt("durationMs",0),cues);
                if(!ids.add(f.id))throw new IOException("Duplicate film key");result.add(f);}
        }
        return result;
    }
}
