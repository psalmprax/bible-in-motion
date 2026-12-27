package org.psalmprax.bibleinmotion;

import android.app.Activity;
import android.content.ClipData;
import android.content.ContentValues;
import android.content.Intent;
import android.net.Uri;
import android.os.Build;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import java.io.*;
import java.util.UUID;

/** Stream browser-generated media/backup files to Android storage or an explicit chooser. */
public final class FileBridge {
    static final int EXPORT_CODE=411;
    static final long LIMIT=160L*1024*1024;
    private final MainActivity host;
    private File current,pendingDocument;
    private OutputStream out;
    private long size;
    private boolean saved;
    FileBridge(MainActivity host){this.host=host;cleanupOld();}
    private void cleanupOld(){
        File root=new File(host.getCacheDir(),ExportProvider.DIR);
        File[] dirs=root.listFiles();
        if(dirs==null)return;
        long age=System.currentTimeMillis()-7L*86400000;
        for(File d:dirs)if(d.isDirectory()&&d.lastModified()<age){File[] files=d.listFiles();if(files!=null)for(File f:files)if(f.isFile())f.delete();d.delete();}
    }
    private static void remove(File f){if(f!=null){File p=f.getParentFile();f.delete();if(p!=null)p.delete();}}
    @JavascriptInterface public synchronized boolean begin(String name,String mime){
        abort(); saved=false;
        if(!ExportProvider.validName(name)||!(name.endsWith(".json")||name.endsWith(".jpg")||name.endsWith(".mp4")||name.endsWith(".webm")||name.endsWith(".bimvoice"))||!ExportProvider.mime(name).equals(mime))return false;
        try{
            File dir=new File(new File(host.getCacheDir(),ExportProvider.DIR),UUID.randomUUID().toString());
            if(!dir.mkdirs())return false;
            current=new File(dir,name);out=new BufferedOutputStream(new FileOutputStream(current));size=0;return true;
        }catch(IOException e){abort();return false;}
    }
    @JavascriptInterface public synchronized boolean part(String b64){
        if(out==null||b64==null||b64.length()>530000){abort();return false;}
        try{
            byte[] data=Base64.decode(b64,Base64.DEFAULT);
            if(size+data.length>LIMIT){abort();return false;}
            out.write(data);size+=data.length;return true;
        }catch(IllegalArgumentException|IOException e){abort();return false;}
    }
    @JavascriptInterface public synchronized void abort(){
        if(out!=null)try{out.close();}catch(IOException ignored){}
        out=null;remove(current);current=null;size=0;
    }
    @JavascriptInterface public synchronized boolean down(){return saved;}
    @JavascriptInterface public synchronized boolean end(boolean share){
        if(out==null||current==null||size==0){abort();return false;}
        try{out.close();}catch(IOException e){abort();return false;}
        out=null; final File f=current; current=null;size=0;final String mime=ExportProvider.mime(f.getName());
        if(share){
            Uri uri=ExportProvider.uri(f.getParentFile().getName(),f.getName());
            host.runOnUiThread(()->{
                try{
                    Intent send=new Intent(Intent.ACTION_SEND).setType(mime).putExtra(Intent.EXTRA_STREAM,uri);
                    send.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    send.setClipData(ClipData.newRawUri("Bible in Motion export",uri));
                    host.startActivity(Intent.createChooser(send,"Share Bible in Motion"));
                }catch(RuntimeException e){host.notice("No app could share the file.");}
            });return true;
        }
        if(Build.VERSION.SDK_INT>=29){
            Uri uri=null;
            try{
                ContentValues meta=new ContentValues();
                meta.put(MediaStore.Downloads.DISPLAY_NAME,f.getName());
                meta.put(MediaStore.Downloads.MIME_TYPE,mime);
                meta.put(MediaStore.Downloads.RELATIVE_PATH,Environment.DIRECTORY_DOWNLOADS+"/Bible in Motion");
                meta.put(MediaStore.Downloads.IS_PENDING,1);
                uri=host.getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI,meta);
                if(uri==null)throw new IOException("No destination");
                copy(f,uri);ContentValues complete=new ContentValues();complete.put(MediaStore.Downloads.IS_PENDING,0);
                if(host.getContentResolver().update(uri,complete,null,null)<1)throw new IOException("Could not publish");
                saved=true;remove(f);return true;
            }catch(RuntimeException|IOException e){if(uri!=null)try{host.getContentResolver().delete(uri,null,null);}catch(RuntimeException ignored){}}
        }
        // Android 7-9 (and fallback): only save after the user picks a location.
        if(pendingDocument!=null){remove(f);return false;}pendingDocument=f;
        host.runOnUiThread(()->{
            try{Intent create=new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType(mime).putExtra(Intent.EXTRA_TITLE,f.getName());host.startActivityForResult(create,EXPORT_CODE);}
            catch(RuntimeException e){documentResult(Activity.RESULT_CANCELED,null);host.notice("No file picker is available.");}
        });return true;
    }
    void documentResult(int result,Intent data){
        File f;
        synchronized(this){f=pendingDocument;pendingDocument=null;}
        if(f==null)return;
        if(result!=Activity.RESULT_OK||data==null||data.getData()==null){remove(f);host.notice("Save cancelled.");return;}
        Uri uri=data.getData();
        new Thread(()->{
            try{copy(f,uri);host.notice("Saved: "+f.getName());}
            catch(IOException|RuntimeException e){host.notice("The file could not be saved.");}
            finally{remove(f);}
        },"bim-save-document").start();
    }
    private void copy(File f,Uri u)throws IOException{
        try(InputStream in=new BufferedInputStream(new FileInputStream(f));OutputStream output=host.getContentResolver().openOutputStream(u,"w")){
            if(output==null)throw new IOException("No destination stream");byte[] b=new byte[65536];int n;while((n=in.read(b))!=-1)output.write(b,0,n);
        }
    }
    @JavascriptInterface public void text(String text){
        if(text==null||text.length()>50000)return;
        host.runOnUiThread(()->{try{host.startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT,text),"Share Scripture"));}catch(RuntimeException e){host.notice("No app could share Scripture.");}});
    }
}
