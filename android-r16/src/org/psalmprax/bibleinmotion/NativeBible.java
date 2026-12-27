package org.psalmprax.bibleinmotion;

import android.content.res.AssetManager;
import org.json.*;
import java.util.*;
import java.io.*;
import java.nio.charset.StandardCharsets;

/** Native data source reads the identical bundled KJV verses as the previous offline player. */
final class NativeBible {
    static final class Book {
        final String id,name;final int chapters,shard;
        Book(String id,String name,int chapters,int shard){this.id=id;this.name=name;this.chapters=chapters;this.shard=shard;}
        public String toString(){return name;}
    }
    interface Source { InputStream open(String path)throws IOException; }
    private final Source assets;
    final List<Book> books=new ArrayList<>();
    private JSONObject cached;private int shard=-1;
    NativeBible(AssetManager assets)throws Exception{this(assets::open);}
    NativeBible(Source assets)throws Exception{
        this.assets=assets;
        JSONArray list=new JSONArray(read("web/native-book-index.json"));
        for(int i=0;i<list.length();i++){JSONArray x=list.getJSONArray(i);books.add(new Book(x.getString(0),x.getString(1),x.getInt(2),x.getInt(3)));}
        if(books.size()!=66)throw new IOException("Incomplete offline index");
    }
    Book book(String id){for(Book b:books)if(b.id.equals(id))return b;return books.get(0);}
    synchronized List<String> chapter(Book b,int chapter)throws Exception{
        if(chapter<1||chapter>b.chapters)throw new IllegalArgumentException("Invalid chapter");
        if(shard!=b.shard||cached==null){cached=new JSONObject(read("web/text/kj"+b.shard+".json"));shard=b.shard;}
        JSONArray v=cached.getJSONArray(b.id).getJSONArray(chapter-1);List<String> out=new ArrayList<>();
        for(int i=0;i<v.length();i++)out.add(v.getString(i));
        return out;
    }
    static final class Passage {
        final Book book;final int chapter;
        Passage(Book book,int chapter){this.book=book;this.chapter=chapter;}
    }
    Passage adjacent(Book b,int chapter,int delta){
        if(delta!=1&&delta!=-1)throw new IllegalArgumentException("Invalid step");
        int c=chapter+delta,index=books.indexOf(b);
        if(c<1){if(index==0)return null;b=books.get(index-1);c=b.chapters;}
        if(c>b.chapters){if(index==books.size()-1)return null;b=books.get(index+1);c=1;}
        return new Passage(b,c);
    }
    static int clampVerse(int verse,int total){return total==0?1:Math.min(Math.max(1,verse),total);}
    private String read(String path)throws IOException{
        try(InputStream in=assets.open(path);ByteArrayOutputStream o=new ByteArrayOutputStream()){
            byte[] buf=new byte[32768];int n;while((n=in.read(buf))!=-1)o.write(buf,0,n);
            return new String(o.toByteArray(),StandardCharsets.UTF_8);
        }
    }
}
