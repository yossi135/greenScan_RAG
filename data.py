from langchain_core.documents import Document

def DOCS():
 DOCS = [

    # ==================== APPLE ====================

    Document(
        page_content=(
            "Apple healthy: A healthy apple tree has dark green shiny leaves "
            "and fully developed fruits with no spots or deformities. "
            "To maintain its health: (1) Ensure regular watering without overwatering. "
            "(2) Prune the trees annually to improve air circulation and light penetration. "
            "(3) Apply organic mulch around the roots. "
            "(4) Monitor the trees regularly for early detection of any disease or pest. "
            "(5) Apply a balanced fertilization program based on soil analysis."
        ),
        metadata={"source": "Apple__healthy",'id':'1'}
    ),


    Document(
        page_content=(
            "Apple black rot: Apple black rot is a fungal disease caused by Botryosphaeria obtusa. "
            "Symptoms: circular brown-black spots on fruits resembling an eye (frogeye), small purple spots on leaves "
            "that turn brown-gray with a purple edge, and red-brown cankers on branches. "
            "Infected fruits turn into dry black mummies. "
            "Treatment and control: (1) Remove dried fruits and dead branches and burn or bury them. "
            "(2) Prune infected parts at least 15 cm outside the infected area. "
            "(3) Spray fungicides such as Captan or Mancozeb from the flowering stage until harvest. "
            "(4) Keep the orchard clean of plant debris."
        ),
        metadata={"source": "Apple__black_rot",'id':'2'}
    ),

    Document(
        page_content=(
            "Apple rust (Cedar-Apple Rust): Apple rust is a fungal disease caused by Gymnosporangium juniperi-virginianae. "
            "The disease requires two hosts: apple trees and eastern red cedar trees (Juniper). "
            "Symptoms on apple: bright yellow-orange spots on the upper surface of leaves in spring, "
            "which develop into tube-like structures on the lower surface. Severe infection causes leaf drop and fruit deformity. "
            "Treatment: (1) Remove nearby cedar trees if possible. "
            "(2) Spray preventive fungicides (Sterol Inhibitors, Mancozeb) at bud break and within 14 days after petal fall. "
            "(3) Plant rust-resistant varieties. "
            "(4) Collect fallen leaves and dispose of them."
        ),
        metadata={"source": "Apple__rust",'id':'3'}
    ),

    Document(
        page_content=(
            "Apple scab: Apple scab is a fungal disease caused by Venturia inaequalis and is one of the most dangerous apple diseases worldwide. "
            "Symptoms: olive-green velvety spots on leaves and fruits, and early deformation and drop of leaves and fruits. "
            "Crop losses can reach 70%. "
            "Treatment: (1) Collect fallen leaves and destroy them after the season to reduce the source of infection. "
            "(2) Spray fungicides (Captan, Mancozeb, Myclobutanil) every 7-14 days from bud swell. "
            "(3) Prune trees to improve air circulation. "
            "(4) Plant resistant varieties to reduce the need for pesticides."
        ),
        metadata={"source": "Apple__scab",'id':'4'}
    ),

    Document(
        page_content=(
            "Apple Cedar rust (Cedar-Apple Rust - dataset2): Cedar apple rust is a fungal disease caused by "
            "Gymnosporangium juniperi-virginianae. It requires two hosts to complete its life cycle: apple and cedar (Juniper). "
            "Symptoms: yellow-orange spots on leaves and fruits in spring, and formation of orange jelly-like galls on cedar. "
            "Treatment: (1) Remove neighboring cedar trees. "
            "(2) Spray fungicides from the Sterol Inhibitors group from the tight cluster stage until 14 days after petal fall. "
            "(3) Plant resistant apple varieties. "
            "(4) Avoid planting apple trees near eastern red cedar."
        ),
        metadata={"source": "Apple___Cedar_apple_rust",'id':'5'}
    ),

    Document(
        page_content=(
            "Apple Black rot (dataset2): Apple black rot is caused by Botryosphaeria obtusa. "
            "Symptoms: circular brown-black spots on fruits (resembling a bull's-eye), rot from the calyx end, "
            "frogeye spots on leaves, and cankers on branches. Fruits turn into dry black mummies. "
            "Treatment: (1) Sanitize the orchard by removing dried fruits and dead branches. "
            "(2) Prune cankers 15 cm below the infection and burn the cut materials. "
            "(3) Spray Captan, Mancozeb, or copper compounds from flowering until harvest. "
            "(4) Pay attention to controlling fire blight disease as it paves the way for black rot."
        ),
        metadata={"source": "Apple___Black_rot",'id':'6'}
    ),


    # ==================== COFFEE ====================

    Document(
        page_content=(
            "Coffee healthy: A healthy coffee plant has shiny green leaves and normally growing fruits (cherries). "
            "To maintain its health: (1) Provide adequate partial shade to reduce stress. "
            "(2) Regular fertilization including boron, zinc, and manganese. "
            "(3) Pruning to improve air circulation within the farm. "
            "(4) Continuous monitoring, especially during periods of high humidity. "
            "(5) Choose resistant varieties when replanting."
        ),
        metadata={"source": "Coffee__healthy",'id':'7'}
    ),

    Document(
        page_content=(
            "Coffee rust: Coffee rust is caused by Hemileia vastatrix and is the most dangerous coffee disease worldwide. "
            "Losses can reach 30-50% of production. "
            "Symptoms: yellow-orange spots on the upper surface of leaves, and orange powder on the lower surface. "
            "Early leaf drop leads to bare branches and reduced production. "
            "Treatment: (1) Spray fungicides such as Cyproconazole and Epoxiconazole. "
            "(2) Manually remove infected leaves to reduce the source of infection. "
            "(3) Improve nutrition with boron, zinc, and manganese. "
            "(4) Plant resistant varieties such as Híbrido de Timor. "
            "(5) Avoid monoculture and diversify crops."
        ),
        metadata={"source": "Coffee__rust",'id':'8'}
    ),

    Document(
        page_content=(
            "Coffee cercospora leaf spot: The disease is caused by Cercospora coffeicola. "
            "It is also known as brown eyespot or iron spot. "
            "Symptoms: circular spots on leaves with a light brown-gray center, brown-purple edge, and yellow halo. "
            "It infects both leaves and fruits. It increases in humid and cold areas. "
            "Treatment: (1) Improve air circulation by regular pruning and increasing spacing between plants. "
            "(2) Drain excess water from the soil and avoid overhead irrigation. "
            "(3) Correct nutrient deficiencies, especially calcium. "
            "(4) Spray Bordeaux mixture or Trichoderma every 20 days. "
            "(5) Remove and destroy infected leaves and fruits."
        ),
        metadata={"source": "Coffee__cercospora_leaf_spot",'id':'9'}
    ),

    # ==================== CORN ====================

    Document(
        page_content=(
            "Corn healthy: A healthy corn plant has broad green leaves with no spots or pests. "
            "To maintain its health: (1) Rotate crops to reduce the buildup of disease-causing agents. "
            "(2) Manage crop residues by plowing or shredding. "
            "(3) Choose hybrids resistant to common diseases in the region. "
            "(4) Spray preventive fungicides when conditions are favorable for disease spread."
        ),
        metadata={"source": "Corn__healthy",'id':'10'}
    ),

    Document(
        page_content=(
            "Corn common rust: The disease is caused by Puccinia sorghi. "
            "Symptoms: oval dark brown-red pustules on both surfaces of leaves, which turn black over time. "
            "The disease favors cool and humid conditions (60-76°F). "
            "Treatment: (1) Planting resistant hybrids is the best solution. "
            "(2) Spray fungicides early when the first pustules appear. "
            "(3) The disease usually does not cause major economic losses in commercial corn, but it is dangerous for sweet corn and seed crops."
        ),
        metadata={"source": "Corn__common_rust",'id':'11'}
    ),

    Document(
        page_content=(
            "Corn common rust - dataset2 (Corn maize Common rust): Common corn rust is caused by Puccinia sorghi. "
            "Symptoms: oval to rectangular brown-red pustules on leaves, present on both surfaces. "
            "It favors cool weather and high humidity. "
            "Treatment: (1) Use resistant hybrids. "
            "(2) Spray fungicides (Triazoles, Strobilurins) if the disease appears early. "
            "(3) Periodically monitor fields during the growing season."
        ),
        metadata={"source": "Corn_(maize)___Common_rust_",'id':'12'}            
        
    ),

    Document(
        page_content=(
            "Corn Northern Leaf Blight: The disease is caused by Exserohilum turcicum. "
            "Symptoms: long oval lesions in the shape of a 'cigar', 2-15 cm long, gray-green then turning brown-gray. "
            "They start from the lower leaves and spread upward. The disease favors moderate temperatures (64-84°F) and high humidity. "
            "Treatment: (1) Plant resistant hybrids. "
            "(2) Rotate crops for one year or more away from corn. "
            "(3) Spray fungicides at the VT-R1 stage (tasseling and first silk). "
            "(4) Manage crop residues by plowing."
        ),
        metadata={"source": "Corn_(maize)___Northern_Leaf_Blight",'id':'13'}
    ),

    Document(
        page_content=(
            "Corn gray leaf spot: The disease is caused by Cercospora zeae-maydis, "
            "one of the most important corn diseases worldwide. "
            "Symptoms: narrow rectangular gray-brown lesions surrounded by a yellow halo, bounded by leaf veins. "
            "They start from the lower leaves about two weeks before tasseling. "
            "The disease favors warm temperatures (27°C) and high humidity (>90%). "
            "Treatment: (1) Plant resistant hybrids. "
            "(2) Rotate crops and avoid repeated corn planting. "
            "(3) Plow to bury crop residues under the soil. "
            "(4) Spray fungicides when 50% of plants are infected before tasseling."
        ),
        metadata={"source": "Corn__gray_leaf_spot",'id':'14'}
    ),

    Document(
        page_content=(
            "Corn healthy - dataset2: A healthy corn plant. "
            "To maintain its health: (1) Rotate crops regularly. "
            "(2) Choose hybrids with good resistance to regional diseases. "
            "(3) Manage crop residues. "
            "(4) Monitor fields regularly from stage V5-V10 until R3."
        ),
        metadata={"source": "Corn_(maize)___healthy",'id':'15'}
    ),

    # ==================== GUAVA ====================

    Document(
        page_content=(
            "Guava healthy: A healthy guava plant has shiny green leaves and normal fruits. "
            "To maintain its health: (1) Provide good soil drainage and avoid waterlogging. "
            "(2) Regular pruning to improve air circulation and light penetration. "
            "(3) Balanced fertilization. "
            "(4) Periodic monitoring to detect diseases early. "
            "(5) Avoid overhead irrigation over leaves and fruits."
        ),
        metadata={"source": "Gauva__healthy",'id':'16'}
    ),

    Document(
        page_content=(
            "Guava diseased: An infected guava plant may suffer from several common diseases: "
            "(1) Anthracnose (black rot): dark sunken lesions on fruits caused by Colletotrichum gloeosporioides. "
            "Treatment: spray fungicides before flowering, prune infected branches, improve air circulation. "
            "(2) Guava Wilt: leaves turn yellow and drop, then the tree dies. There is no cure; prevention is by planting resistant varieties. "
            "(3) Powdery Mildew: white powder on leaves. "
            "Treatment: spray sulfur, neem oil, or Potassium bicarbonate. "
            "(4) Guava Rust: discoloration, drying, and drop of leaves. "
            "Treatment: spray fungicides at the right time and improve drainage and nutrition."
        ),
        metadata={"source": "Gauva__diseased"}
    ),
]

 return DOCS