#import xml.etree.ElementTree as ET
import lxml.etree as ET    # require pip install lxml
from xml.dom import minidom
import os
import sys

xoj_file_in = 'tmp_xoj'
try:
    xoj_file_in = sys.argv[1]
except:
    pass

xoj_path = "/tmp"
try:
    xoj_path = sys.argv[2]
except:
    pass

tree = ET.parse(xoj_file_in)
root = tree.getroot()
#print (root.tag)
xournal_attrib = root.attrib
doc_type=None
doc_domain=None
doc_filename=None
for main_elem in root:
    if main_elem.tag == "title":
        title =  main_elem.text
    if main_elem.tag == "page":
        page = main_elem
        page_num = None
        page_attrib = page.attrib
        for elem in page:
            if elem.tag == "title":
                title =  elem.attrib
            if elem.tag == "background":
                if 'pageno' in elem.attrib.keys():
                    page_num = elem.attrib['pageno']
                    print ("porcess page",page_num)
                if 'type' in elem.attrib.keys():
                    doc_type = elem.attrib['type']
                if 'domain' in elem.attrib.keys():
                    doc_domain = elem.attrib['domain']
                if 'filename' in elem.attrib.keys():
                    doc_filename = elem.attrib['filename']
            if elem.tag == "layer":
                t_layer = []
                for layer_elem in elem:
                    t_layer.append(layer_elem)
        if not page_num is None:
            r = ET.Element("xournal",attrib=xournal_attrib)
            t =  ET.SubElement(r,"title")
            t.text = title
            p = ET.SubElement(r,"page",attrib=page_attrib)    
            b_attrib = {}
            b_attrib["type"] = doc_type
            b_attrib["domain"] = doc_domain
            b_attrib["filename"] = doc_filename
            b_attrib["pageno"] = page_num
            b = ET.SubElement(p,"background", attrib=b_attrib)
            #b.set('domain', doc_domain)
            #b.set('type', doc_type)
            l = ET.SubElement(p,"layer")
            for layer_elem in t_layer:
                s = ET.SubElement(l,layer_elem.tag,attrib=layer_elem.attrib)
                s.text = layer_elem.text#[1:-1]
            #print (ET.dump(r))
            #print (ET.tostring(r))
            st = ET.tostring(r)
            xmlstr = minidom.parseString(st).toprettyxml(indent = "")
            #print (xmlstr)
            tst=xmlstr.split('\n')
            stout=""
            for st in xmlstr.split('\n'):
                #print (st)
                change = False
                st1 = "<background "
                if st.startswith("<background"):
                    i1 = st.find('type="pdf"')
                    if i1 > 0:
                        change = True
                        st1 += 'type="pdf"'
                        st1 += st[11:i1]
                        st1 += st[i1+10:]
                if change:
                    stout+=(st1+'\n')
                else:
                    stout+=(st+'\n')
            #print (stout)
            #print (ET.tostring(r, pretty_print=True))
            file_page_xml = "page_%4.4d.xml"%(int(page_num)*10)
            file_page_xoj = "page_%4.4d.xoj"%(int(page_num)*10)
            full_file_page_xml = os.path.join(xoj_path,file_page_xml)
            full_file_page_xoj = os.path.join(xoj_path,file_page_xoj)
            
            fp = open (full_file_page_xml,"w")
            fp.write (stout)
            fp.close()
            
            cmd = "gzip -c %s > %s"%(full_file_page_xml,full_file_page_xoj)
            os.system(cmd)
            cmd = "rm %s"%(full_file_page_xml)
            os.system(cmd)

            #if int(page_num) > 2:
            #    break                              
#print (doc_type)
#print (doc_domain)
#print (doc_filename)
        
