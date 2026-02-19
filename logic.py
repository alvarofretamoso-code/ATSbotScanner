from pdfminer.high_level import extract_text
import regex
import re
from unidecode import unidecode
import string
import random


caracteres_prohibidos = '0123456789!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~¡¿•○▪►'


#--skills
lenguajes = [
"python","java","javascript","typescript","c","cpp","csharp","go","rust",
"php","ruby","kotlin","swift","scala","r","matlab","bash","powershell",
"perl","haskell","lua","groovy","dart","objectivec","assembly",
"fortran","cobol","scratch","solidity","vba","ada","julia","nim",
"elixir","erlang","crystal","zig","ocaml","prolog","fsharp","scheme",
"smalltalk","awk","postscript","gdscrip","hack","apex","abap","clojure",
"kornshell","shell","plsql","tcl","vala","red","squirrel","haxe",
"foxpro","powerscript","delphi","objectivej","chapel","gambas","janus",
"ring","modula2","idris","gosu","rexx","openedge","monkeyc",
"powerbuilder","nimrod","xplusplus","purescript","reasonml","vhdl",
"verilog","scratch3","assemblyx86","assemblyarm","elm","pony",
"abapobjects","brainfuck","backend","frontend","fullstack","scripting",
"automation","refactoring","debugging","testing","profiling",
"optimization","concurrency","multithreading","async","await",
"threading","memory","pointers","oop","fp","procedural","modular",
"libraries","frameworks","compilation","interpretation","bytecode",
"jvm","clr","runtime","garbagecollection","serialization",
"deserialization","parsing","lexing","syntax","semantics","algorithms",
"datastructures","recursion","iteration","loops","conditions",
"exceptions","logging","monitoring","performance","latency","throughput",
"scalability","portability","crossplatform","cli","tooling","sockets",
"networking","encryption","hashing","security","auth","authorization",
"tokens","sessions","apis","rest","grpc","soap","rpc","json","xml",
"yaml","toml","protobuf","avro","thrift","streams","pipelines",
"batching","queues","workers","jobs","schedulers","cron","timers",
"events","callbacks","promises","futures","actors","coroutines",
"virtualization","containers","sandboxing","sandbox","emulation",
"compilers","interpreters","transpilers","linters","formatters",
"staticanalysis","dynamicanalysis","unit","integration","system",
"acceptance","mocking","stubbing","coverage","ci","cd","pipelines",
"builds","artifacts","packages","dependencies","versioning","semantic",
"release","patch","hotfix","rollback","migration","upgrade","downgrade",
"legacy","modernization","rewrite","refactor","maintainability",
"readability","documentation","comments","standards","conventions",
"styleguide","naming","architecture","layers","modules","services",
"monolith","microservices","eventdriven","soa","hexagonal","clean",
"onion","mvc","mvvm","mvp","flux","cqrs","es","ddd"
]
web = [
"html","html5","css","css3","sass","less","bootstrap","tailwind",
"materialui","chakraui","react","reactnative","angular","vue","svelte",
"jquery","alpinejs","ember","backbone","nextjs","nuxt","remix","gatsby",
"webpack","vite","parcel","rollup","babel","node","nodejs","express",
"nestjs","deno","koa","hapi","django","flask","fastapi","tornado",
"pyramid","spring","springboot","springmvc","hibernate","dotnet",
"aspnet","blazor","entityframework","laravel","symfony","codeigniter",
"rails","sinatra","graphql","apollo","restapi","soap","grpc","socketio",
"websockets","oauth","jwt","redux","mobx","zustand","ngrx","pinia",
"vuex","microfrontend","pwa","serviceworkers","swagger","openapi",
"postman","nginx","apache","iis","handlebars","mustache","twig","jsp",
"thymeleaf","razor","strapi","contentful","wordpress","drupal","joomla",
"seo","sem","accessibility","a11y","wcag","performance","lighthouse",
"corewebvitals","ssr","csr","isr","hydration","routing","middlewares",
"cors","cookies","sessions","cache","caching","cdn","edge","proxy",
"reverseproxy","loadbalancer","compression","minification","bundling",
"tree shaking","code splitting","lazyloading","prefetch","preload",
"http","https","http2","http3","tls","ssl","headers","statuscodes",
"redirects","rewrites","forms","validation","sanitization","csrf",
"xss","csp","authentication","authorization","roles","permissions",
"users","profiles","dashboards","admin","backoffice","frontendops",
"webops","devops","platform","hosting","deploy","deployment","build",
"release","rollback","monitoring","logging","tracing","metrics",
"analytics","tagging","events","pixels","cookieslaw","gdpr","ccpa",
"privacy","consent","iab","abtesting","experiments","featureflags",
"toggles","rollouts","canary","bluegreen","observability","uptime",
"healthchecks","statuspage","incidents","alerts","notifications"
]
bases_datos = [
"sql","mysql","postgresql","postgres","sqlite","oracle","sqlserver",
"mariadb","db2","teradata","mongodb","redis","cassandra","couchdb",
"dynamodb","firebase","firestore","neo4j","arangodb","elasticsearch",
"opensearch","solr","influxdb","timescaledb","bigquery","redshift",
"snowflake","hbase","clickhouse","realm","rocksdb","leveldb",
"parquet","avro","orc","deltalake","s3","minio","azureblob","gcs",
"datawarehouse","datalake","etl","elt","hadoop","spark","pyspark",
"flink","kafka","rabbitmq","activemq","zeromq","presto","trino",
"hive","pig","airflow","dbt","databricks","greenplum","vertica",
"informix","cosmosdb","faunadb","supabase","oracleplsql","tsql",
"nosql","newsql","memcached","couchbase","riak","timeseriesdb",
"graphdb","objectstorage","columnardb","relational","transactional",
"acid","base","replication","sharding","partitioning","indexing",
"indexes","btree","hashindex","fulltext","gis","spatial","jsonb",
"schemas","tables","views","materializedviews","procedures",
"functions","triggers","constraints","primarykey","foreignkey",
"normalization","denormalization","joins","subqueries","aggregations",
"groupby","orderby","windowfunctions","ctes","locking","deadlocks",
"isolation","serializable","readcommitted","repeatableread",
"backup","restore","snapshot","pointintime","migration","versioning",
"seeding","fixtures","orm","hibernate","sequelize","typeorm","prisma",
"querybuilder","performance","tuning","explain","analyze","plans",
"latency","throughput","scalability","availability","durability",
"consistency","eventualconsistency","replicas","clusters","nodes",
"failover","highavailability","monitoring","alerts","metrics",
"audit","encryption","atrest","intransit","roles","permissions",
"authentication","authorization","users","tenants","multitenant",
"compliance","gdpr","backupjobs","retention","archiving","coldstorage",
"hotstorage","datapipelines","ingestion","streaming","batch",
"realtime","nearreal","cdc","changecapture","etltools","connectors",
"sources","sinks","brokers","topics","partitions","offsets",
"schemasregistry","serialization","deserialization","protobuf",
"avroschema","jsonschema","datagovernance","catalog","lineage",
"metadata","quality","profiling","cleansing","deduplication",
"validation","reconciliation","reporting","analytics","bi","olap",
"oltp","star","snowflake","facttables","dimensiontables","cubes"
]
data_ia = [
"dataanalysis","datascience","bigdata","machinelearning",
"deeplearning","nlp","computervision","pandas","numpy","scikitlearn",
"scipy","tensorflow","pytorch","keras","xgboost","lightgbm",
"huggingface","transformers","llm","opencv","spacy","nltk","stanza",
"powerbi","tableau","looker","spark","pyspark","hadoop","flink",
"airflow","mlflow","featureengineering","modeldeployment",
"timeseries","statistics","regression","classification","clustering",
"reinforcementlearning","bayesiananalysis","abtesting",
"datavisualization","matplotlib","seaborn","plotly","datamining",
"etlpipelines","datawrangling","predictivemodeling",
"recommendationsystems","anomalydetection","chatbots","rag",
"vectordatabase","embeddings","finetuning","cnn","rnn","lstm","gan",
"bert","gpt","prompting","promptengineering","tokenization",
"attention","selfattention","transformer","encoder","decoder",
"pretraining","finetune","inference","evaluation","metrics","accuracy",
"precision","recall","f1score","roc","auc","confusionmatrix",
"crossvalidation","hyperparameters","gridsearch","randomsearch",
"bayesianoptimization","pipelines","mlops","deployment","serving",
"monitoring","driftdetection","datadrift","modeldrift","retraining",
"experimentation","tracking","versioning","datasets","labels",
"annotation","groundtruth","augmentation","sampling","imbalance",
"oversampling","undersampling","featureselection","dimensionality",
"pca","tsne","umap","clustering","kmeans","dbscan","hierarchical",
"classifiers","regressors","trees","randomforest","boosting",
"adaboost","gradientboosting","ensembles","stacking","bagging",
"svm","knn","naivebayes","linear","logistic","ridge","lasso",
"elasticnet","timeseriesforecasting","arima","sarima","prophet",
"lstmforecast","anomalydetection","outliers","isolationforest",
"autoencoders","recommender","collaborative","contentbased",
"hybrid","similarity","cosine","euclidean","ranking","search",
"retrieval","informationretrieval","nlpops","textmining",
"sentiment","topicmodeling","lda","ner","pos","summarization",
"translation","speech","asr","tts","vision","detection",
"classification","segmentation","ocr","multimodal","fusion",
"pipelines","datapreprocessing","cleaning","normalization",
"standardization","scaling","encoding","onehot","labelencoding"
]
herramientas = [
"git","github","gitlab","bitbucket","jira","confluence","trello",
"asana","postman","swagger","openapi","pytest","unittest","nose",
"jest","mocha","selenium","cypress","playwright","junit","testng",
"tdd","bdd","ddd","agile","scrum","kanban","xp","safe","cleancode",
"solid","designpatterns","microservices","eventdriven","soa","uml",
"bpmn","vscode","intellij","eclipse","androidstudio","xcode","figma",
"adobexd","photoshop","linuxcli","windowscli","terminal","bash","zsh",
"docker","dockercompose","kubernetes","helm","virtualbox","vagrant",
"ansible","terraform","wireshark","putty","notion","slack","teams",
"zoom","maven","gradle","npm","yarn","pnpm","make","cmake","bazel",
"ci","cd","jenkins","githubactions","gitlabci","azuredevops",
"bitbucketpipelines","circleci","travisci","sonarqube","eslint",
"prettier","stylelint","husky","lintstaged","commitlint","conventional",
"semanticrelease","versioning","artifacts","repositories","nexus",
"artifactory","monitoring","logging","prometheus","grafana","elk",
"opentelemetry","datadog","newrelic","sentry","pagerduty","alerts",
"incidents","runbooks","oncall","itil","itsm","servicenow","freshdesk",
"zendesk","ticketing","support","helpdesk","remote","rdp","ssh",
"vpn","networking","firewalls","proxies","loadbalancers","nginx",
"apache","iis","security","iam","sso","oauth","jwt","secrets",
"vault","keymanagement","encryption","backup","restore","snapshot",
"disasterrecovery","bcp","compliance","gdpr","iso27001","pci",
"documentation","markdown","readme","wiki","knowledgebase",
"collaboration","planning","roadmap","backlog","estimation",
"storypoints","retrospective","standup","demo","delivery"
]
herramientas_informaticas = [
"excel","word","powerpoint","outlook","office","office365",
"googledocs","googlesheets","googleslides","powerbi","tableau",
"looker","datastudio","qlik","qlikview","qliksense","metabase",
"superset","sql","mysql","postgres","oracle","access","vba",
"macros","sap","saphana","sapmm","sapfi","sapco","salesforce",
"crm","erp","teams","slack","zoom","meet","trello","asana","jira",
"notion","confluence","windows","windows10","windows11","linux",
"macos","reporting","dashboards","kpis","metricas","dataanalysis",
"analisisdatos","controlgestion","gestionadministrativa",
"administracion","facturacion","contabilidad","presupuestos",
"costos","inventarios","compras","ventas","logistica","rrhh",
"nomina","liquidaciones","proveedores","clientes","contratos",
"documentacion","archivos","digitalizacion","workflow","procesos",
"formularios","plantillas","automatizacion","macros","scripts",
"powerquery","powerpivot","tablasdinamicas","graficos","indicadores",
"seguimiento","planificacion","agenda","calendarios","emails",
"correspondencia","presentaciones","informes","reportes","minutas",
"actas","basesdatos","registros","validacion","control","auditoria",
"compliance","normativas","procedimientos","manuales","capacitacion",
"soporte","asistencia","mesaayuda","tickets","priorizacion",
"resolucion","escalamiento","usuarios","perfiles","roles",
"permisos","seguridad","backups","restauracion","almacenamiento",
"nube","onedrive","googledrive","dropbox","sharepoint","intranet",
"portales","accesos","credenciales","productividad","eficiencia",
"optimizacion","organizacion","planillas","formulariosonline",
"aprobaciones","seguimiento","metricas","objetivos","resultados"
]

skills =(lenguajes + web + bases_datos + herramientas + data_ia + herramientas_informaticas)

#--seniority
seniority = [
    "trainee",
    "intern",
    "junior",
    "jr",
    "junior developer",
    "semi senior",
    "ssr",
    "mid",
    "mid level",
    "senior",
    "sr",
    "senior developer",
    "lead",
    "tech lead",
    "team lead",
    "principal",
    "staff",
    "architect",
    "solution architect",
    "software architect",
    "head",
    "manager",
    "engineering manager",
    "director",
    "cto"
]

#--años de experiencia
experiencia = [
    "sin experiencia",
    "primer empleo",
    "menos de un ano",
    "1 ano",
    "1+ ano",
    "2 anos",
    "2+ anos",
    "3 anos",
    "3+ anos",
    "4 anos",
    "4+ anos",
    "5 anos",
    "5+ anos",
    "6 anos",
    "7 anos",
    "8 anos",
    "10 anos",
    "mas de 10 anos",
    "+1 ano",
    "+2 ano",
    "+3 ano",
    "+5 ano"
]

#--educación
educacion = [
    "secundario",
    "secundario completo",
    "secundario incompleto",
    "escuela secundaria",
    "bachiller",
    "bachillerato",
    "titulo secundario",
    "tecnico",
    "tec",
    "tecnicatura",
    "titulo tecnico",
    "titulo tecnicatura",
    "terciario",
    "estudios terciarios",
    "titulo terciario",
    "universitario",
    "universitario en curso",
    "estudiante universitario",
    "estudiante de grado",
    "cursando universidad",
    "cursando carrera",
    "carrera en curso",
    "licenciatura",
    "lic",
    "lic.",
    "licenciado",
    "licenciada",
    "ingenieria",
    "ing",
    "ing.",
    "ingeniero",
    "ingeniera",
    "grado universitario",
    "titulo universitario",
    "posgrado",
    "postgrado",
    "posgr",
    "posg",
    "postgr",
    "post gr",
    "especializacion",
    "esp",
    "esp.",
    "diplomatura",
    "diploma",
    "maestria",
    "master",
    "msc",
    "m.sc",
    "magister",
    "doctorado",
    "doctor",
    "doctora",
    "dr",
    "dr.",
    "dra",
    "dra.",
    "phd",
    "ph.d"
]

#--idiomas
idiomas = [
    "espanol",
    "espanol nativo",
    "nativo",
    "lengua materna",
    "idioma nativo",
    "ingles",
    "ingles tecnico",
    "ingles it",
    "ingles profesional",
    "ingles basico",
    "ingles inicial",
    "ingles intermedio",
    "ingles intermedio alto",
    "ingles avanzado",
    "ingles fluido",
    "ingles bilingue",
    "en",
    "eng",
    "eng.",
    "english",
    "advanced english",
    "technical english",
    "business english",
    "a1",
    "a2",
    "b1",
    "b2",
    "c1",
    "c2",
    "ingles a1",
    "ingles a2",
    "ingles b1",
    "ingles b2",
    "ingles c1",
    "ingles c2",
    "portugues",
    "portugues basico",
    "portugues intermedio",
    "portugues avanzado",
    "portugues fluido",
    "portuguese",
    "frances",
    "frances basico",
    "frances intermedio",
    "frances avanzado",
    "french",
    "italiano",
    "italiano basico",
    "italiano intermedio",
    "italiano avanzado",
    "italian",
    "aleman",
    "aleman basico",
    "aleman intermedio",
    "aleman avanzado",
    "german",
    "chino",
    "chino mandarin",
    "mandarin",
    "mandarin chinese",
    "japones",
    "japanese",
    "ruso",
    "russian",
    "coreano",
    "korean",
    "holandes",
    "dutch",
    "sueco",
    "swedish"
]

#--softkills
soft_skills = [
    "comunicacion",
    "trabajo en equipo",
    "liderazgo",
    "pensamiento analitico",
    "resolucion de problemas",
    "autonomia",
    "proactividad",
    "adaptabilidad",
    "gestion del tiempo",
    "pensamiento critico",
    "responsabilidad",
    "orientacion a resultados",
    "capacidad de aprendizaje",
    "organizacion",
    "empatia"
]

#--ponderacion
pesos_todas_categorias={
"skills" : 33.75,
"seniority" : 20.55,
"idioma" : 7.33,
"experiencia" : 17.89,
"sk" : 13.15,
"educacion" : 7.33
}

#--mensajes según ponderación
textos_ideal = [
"""Tu perfil presenta una coincidencia muy alta con la oferta analizada. Las habilidades técnicas, el nivel profesional y los requisitos centrales del puesto están alineados con tu experiencia. Esto indica que tu CV es altamente relevante y competitivo frente a otros candidatos. Es probable que superes sin problemas los filtros ATS iniciales y avances a instancias técnicas. Recomendación: destacá proyectos concretos relacionados con la oferta y adaptá tu resumen profesional al rol.""",
"""El nivel de match entre tu perfil y la oferta es sobresaliente. Contás con las tecnologías, conocimientos y trayectoria que la empresa está buscando, lo que posiciona tu candidatura en un lugar muy favorable. Este tipo de coincidencia suele ubicar al candidato entre los perfiles priorizados por reclutadores. Recomendación: enfatizá resultados medibles y logros vinculados al puesto.""",
"""Tu CV muestra una alineación muy fuerte con los requisitos del puesto. Las competencias técnicas, la experiencia y el seniority coinciden con lo esperado para el rol, lo que sugiere un encaje profesional sólido. Este nivel de compatibilidad suele traducirse en altas probabilidades de avanzar en el proceso. Recomendación: reforzá en tu CV las tecnologías clave mencionadas en la oferta.""",
"""La coincidencia detectada entre tu perfil y la oferta es muy alta. Tu experiencia y conocimientos cubren la mayoría de los puntos críticos del puesto, lo que te posiciona como un candidato altamente competitivo. En procesos con ATS, este tipo de perfil suele pasar los filtros iniciales sin dificultad. Recomendación: asegurate de resaltar las herramientas específicas solicitadas por la empresa.""",
"""El análisis indica que tu perfil encaja de manera excelente con la oferta. Las habilidades técnicas, el nivel profesional y la experiencia general coinciden con los requisitos del rol, lo que sugiere un match sólido. Este tipo de alineación suele aumentar significativamente las probabilidades de entrevista. Recomendación: adaptá el resumen profesional al lenguaje de la oferta.""",
"""Tu perfil presenta un nivel de compatibilidad muy alto con el puesto. Contás con gran parte de las habilidades, conocimientos y trayectoria que la empresa busca, lo que te convierte en un candidato fuerte dentro del proceso. Este nivel de match suele posicionar el CV entre los priorizados. Recomendación: destacá proyectos reales donde aplicaste estas tecnologías.""",
"""El match entre tu CV y la oferta es muy favorable. Tus competencias técnicas y tu experiencia coinciden con los requisitos clave del puesto, lo que indica un buen encaje profesional. En términos de selección, esto suele implicar buenas chances de avanzar a entrevistas. Recomendación: reforzá logros concretos y resultados obtenidos en roles similares.""",
"""Tu perfil muestra una alineación clara con los requisitos del puesto. Las tecnologías, el nivel profesional y la experiencia coinciden con lo solicitado, lo que sugiere una candidatura fuerte. Este tipo de coincidencia suele captar rápidamente la atención de reclutadores. Recomendación: asegurate de que las palabras clave del puesto aparezcan en tu CV.""",
"""El análisis refleja una compatibilidad muy alta entre tu perfil y la oferta. Tu experiencia y conocimientos se ajustan al contexto del rol, lo que aumenta las probabilidades de superar los filtros automáticos y humanos. Recomendación: poné en primer plano los proyectos más relacionados con la posición.""",
"""Tu CV presenta un match sólido con la oferta laboral. Las habilidades técnicas y el recorrido profesional coinciden con lo esperado para el puesto, lo que indica un encaje consistente. Este tipo de alineación suele favorecer el avance en procesos de selección. Recomendación: destacá métricas de impacto y resultados medibles.""",
"""La coincidencia entre tu perfil y la oferta es alta y consistente. Contás con los conocimientos y la experiencia que el rol requiere, lo que te posiciona como un candidato competitivo dentro del proceso. Recomendación: reforzá en tu CV las herramientas y tecnologías mencionadas explícitamente en la oferta.""",
"""Tu perfil encaja muy bien con los requisitos del puesto. La experiencia, las habilidades y el nivel profesional detectados coinciden con lo que la empresa está buscando, lo que sugiere un match fuerte. Este escenario suele traducirse en mayores posibilidades de entrevista. Recomendación: ajustá el resumen inicial del CV al rol específico.""",
"""El análisis indica que tu perfil cumple ampliamente con las exigencias de la oferta. Las competencias técnicas y el seniority están alineados con el puesto, lo que refuerza tu posicionamiento como candidato relevante. Recomendación: priorizá en tu CV las experiencias más vinculadas al rol.""",
"""Tu CV muestra una compatibilidad muy positiva con la oferta laboral. Contás con habilidades y experiencia que coinciden con los requisitos principales del puesto, lo que te sitúa en una posición favorable dentro del proceso. Recomendación: destacá responsabilidades similares a las del rol buscado.""",
"""El nivel de coincidencia detectado entre tu perfil y la oferta es muy alto. Tu experiencia, conocimientos y nivel profesional encajan con lo solicitado, lo que sugiere un buen potencial de avance en el proceso. Recomendación: optimizá el CV resaltando las tecnologías y logros más relevantes para el puesto."""
]

textos_muy_bueno = [
"""Tu perfil presenta una coincidencia muy sólida con la oferta analizada. Las habilidades técnicas y el nivel profesional están bien alineados con lo que busca la empresa, lo que indica que tu candidatura es competitiva dentro del proceso. Aunque podría haber algunos puntos a reforzar, el encaje general es muy positivo. Recomendación: destacá proyectos donde aplicaste las tecnologías clave del puesto.""",
"""El análisis muestra que tu perfil tiene un nivel de match muy bueno con la oferta. Contás con gran parte de las competencias técnicas y experiencia que el rol requiere, lo que te posiciona como un candidato relevante. Este tipo de coincidencia suele permitir superar filtros ATS sin dificultad. Recomendación: reforzá en tu CV las herramientas más específicas solicitadas.""",
"""Tu CV evidencia una alineación fuerte con los requisitos del puesto. Las habilidades principales coinciden con lo solicitado y tu experiencia resulta adecuada para el nivel del rol. Si bien podría haber algunos aspectos a optimizar, tu perfil se encuentra bien posicionado para avanzar. Recomendación: ajustá el resumen profesional al lenguaje de la oferta.""",
"""El nivel de coincidencia entre tu perfil y la oferta es muy favorable. Contás con la mayoría de los conocimientos técnicos y experiencia que la empresa está buscando, lo que te ubica como un candidato competitivo. Recomendación: resaltá logros concretos y resultados medibles vinculados a estas tecnologías.""",
"""Tu perfil muestra un match muy bueno con la posición analizada. Las competencias técnicas y el seniority coinciden en gran medida con lo requerido, lo que indica un encaje profesional consistente. Este nivel de compatibilidad suele traducirse en buenas probabilidades de entrevista. Recomendación: enfatizá las experiencias más relevantes para el rol.""",
"""El análisis indica que tu perfil encaja bien con la oferta laboral. Tenés muchas de las habilidades y conocimientos que el puesto exige, lo que refuerza tu posicionamiento dentro del proceso. Recomendación: asegurate de que las palabras clave del puesto aparezcan claramente en tu CV.""",
"""Tu CV presenta una compatibilidad muy positiva con los requisitos del puesto. Las tecnologías principales están cubiertas y tu experiencia se ajusta al contexto del rol, lo que sugiere un buen potencial de avance. Recomendación: priorizá en tu CV los proyectos más vinculados a la posición.""",
"""La coincidencia detectada entre tu perfil y la oferta es alta. Contás con una base técnica sólida y experiencia relevante para el puesto, lo que te convierte en un candidato competitivo. Recomendación: reforzá en el CV las responsabilidades que se asemejen a las del rol buscado.""",
"""Tu perfil muestra una alineación clara con la oferta laboral. Si bien podría haber algunos aspectos a complementar, la base técnica y profesional coincide con lo esperado. Este nivel de match suele resultar suficiente para avanzar en etapas iniciales del proceso. Recomendación: destacá resultados concretos de tu trabajo previo.""",
"""El análisis refleja que tu perfil cumple con buena parte de los requisitos del puesto. Las habilidades principales están presentes y tu trayectoria profesional resulta coherente con el nivel solicitado. Recomendación: optimizá el CV resaltando las herramientas más específicas mencionadas en la oferta.""",
"""Tu CV evidencia una coincidencia fuerte con el rol analizado. Las competencias técnicas y la experiencia detectada indican que tu perfil se ajusta bien a la posición, lo que aumenta tus probabilidades de ser considerado. Recomendación: reforzá el apartado de logros y proyectos relevantes.""",
"""El match entre tu perfil y la oferta es muy positivo. Contás con conocimientos y experiencia que coinciden con lo que la empresa busca, lo que te posiciona como un candidato interesante para el proceso. Recomendación: ajustá el resumen inicial del CV para alinearlo con el puesto.""",
"""Tu perfil presenta un encaje consistente con la oferta laboral. Las habilidades principales están cubiertas y tu experiencia resulta acorde al rol, lo que sugiere buenas chances de avanzar. Recomendación: resaltá las tecnologías clave y su aplicación práctica en tu trayectoria.""",
"""El análisis indica que tu candidatura es fuerte para esta posición. Si bien podría haber algunos puntos a mejorar, tu base técnica y experiencia coinciden con los requisitos del puesto. Recomendación: priorizá en el CV las experiencias más relacionadas con el rol.""",
"""Tu CV muestra una compatibilidad muy buena con la oferta analizada. Las competencias detectadas se alinean con lo que la empresa busca y tu perfil resulta competitivo dentro del proceso. Recomendación: reforzá las palabras clave y logros vinculados a la posición."""
]

textos_parcial = [
"""El análisis indica que tu perfil tiene una coincidencia parcial con la oferta. Se detectan algunos puntos alineados con el puesto, aunque también aparecen brechas en habilidades o experiencia solicitada. Esto ubica tu candidatura en un nivel intermedio de compatibilidad. Recomendación: revisá la oferta y reforzá en tu CV las tecnologías o responsabilidades más relevantes.""",
"""Tu perfil presenta coincidencias con la oferta, pero no de forma completa. Contás con ciertos conocimientos y experiencia vinculados al rol, aunque algunos requisitos importantes no aparecen con claridad en tu CV. Este nivel de match suele depender mucho de la interpretación del reclutador. Recomendación: incorporá palabras clave del puesto y destacá proyectos relacionados.""",
"""El match detectado entre tu CV y la oferta es parcial. Se identifican habilidades alineadas con el rol, pero también faltan elementos que la empresa considera importantes. Esto no descarta tu candidatura, pero puede reducir su prioridad inicial. Recomendación: reforzá las áreas técnicas más cercanas al puesto.""",
"""Tu perfil muestra compatibilidad en algunos aspectos del puesto, aunque no cubre todos los requisitos principales. Este tipo de coincidencia suele dejar al candidato en evaluación, dependiendo del volumen de postulaciones. Recomendación: ajustá el CV resaltando experiencias o conocimientos que se acerquen más al rol.""",
"""El análisis refleja una coincidencia intermedia entre tu perfil y la oferta laboral. Tenés ciertos conocimientos relevantes, pero existen brechas en habilidades o experiencia que podrían influir en la selección. Recomendación: priorizá en tu CV las herramientas o tareas más relacionadas con la posición.""",
"""Tu CV evidencia un encaje parcial con la oferta. Algunas competencias coinciden con lo solicitado, aunque el conjunto general no alcanza una alineación completa. Este escenario suele ser competitivo si el reclutador busca perfiles con potencial de desarrollo. Recomendación: reforzá logros concretos vinculados al rol.""",
"""Se detecta una coincidencia moderada entre tu perfil y el puesto. Contás con ciertos conocimientos útiles para la posición, pero también faltan elementos clave que la oferta menciona. Recomendación: incorporá en tu CV cursos, proyectos o experiencias que reduzcan esa brecha.""",
"""El nivel de match entre tu CV y la oferta es parcial. Existen puntos de contacto con el rol, aunque no todos los requisitos aparecen cubiertos. Esto suele implicar que tu candidatura dependa del contexto del proceso y del perfil buscado por la empresa. Recomendación: optimizá el CV con palabras clave específicas.""",
"""Tu perfil presenta algunos elementos alineados con la oferta, pero no de forma completa. Este tipo de compatibilidad puede resultar suficiente en búsquedas amplias o con foco en potencial. Recomendación: destacá las experiencias más cercanas al rol y minimizá información menos relevante.""",
"""El análisis muestra que tu candidatura tiene coincidencias con el puesto, aunque no cubre todos los requisitos principales. Esto ubica tu perfil en una zona intermedia dentro del proceso de selección. Recomendación: reforzá en tu CV las habilidades que más se acerquen a lo solicitado.""",
"""Tu CV presenta una compatibilidad parcial con la oferta laboral. Se detectan conocimientos útiles para el rol, pero también faltan elementos que podrían aumentar tu competitividad. Recomendación: sumá ejemplos concretos donde aplicaste habilidades similares a las requeridas.""",
"""La coincidencia entre tu perfil y la oferta es moderada. Contás con algunos puntos fuertes vinculados al puesto, aunque también existen diferencias que pueden influir en la evaluación inicial. Recomendación: ajustá el CV resaltando las experiencias más alineadas.""",
"""El análisis indica que tu perfil comparte ciertas características con el puesto, pero no alcanza una coincidencia completa. Este escenario suele implicar que la decisión dependa del reclutador o del contexto de la búsqueda. Recomendación: reforzá la visibilidad de las habilidades técnicas más cercanas al rol.""",
"""Tu candidatura muestra una alineación parcial con la oferta. Algunas habilidades coinciden con lo solicitado, aunque no aparecen todos los requisitos principales. Recomendación: optimizá tu CV incluyendo herramientas, proyectos o resultados que se acerquen al perfil buscado.""",
"""El match detectado es intermedio. Tu perfil contiene elementos relevantes para la posición, pero no cubre completamente lo que la empresa está buscando. Recomendación: revisá la oferta y adaptá tu CV para reducir las diferencias identificadas."""
]

textos_bajo = [
"""El análisis indica que la coincidencia entre tu perfil y la oferta es baja. Se detectan pocas habilidades o experiencias alineadas con los requisitos principales del puesto. Esto suele implicar que el CV no sea priorizado en filtros iniciales. Recomendación: enfocá tus postulaciones en roles más cercanos a tu perfil actual o reforzá las competencias más demandadas en este tipo de puestos.""",
"""Tu perfil presenta una compatibilidad limitada con la oferta evaluada. La mayoría de los requisitos clave no aparecen reflejados en tu CV, lo que reduce la probabilidad de avanzar en el proceso. Esto no invalida tu perfil, sino que sugiere que el rol apunta a otro enfoque profesional. Recomendación: priorizá búsquedas más alineadas o trabajá en desarrollar habilidades específicas del área.""",
"""El match detectado entre tu CV y la oferta es bajo. Se identifican pocas coincidencias relevantes, lo que sugiere que la empresa está buscando un perfil con características distintas a las tuyas en este momento. Recomendación: analizá qué habilidades faltan y evaluá si vale la pena incorporarlas según tus objetivos profesionales.""",
"""El nivel de coincidencia con el puesto resulta reducido. Las habilidades técnicas, experiencia o seniority solicitadas no aparecen con claridad en tu perfil, lo que suele afectar la visibilidad del CV en procesos ATS. Recomendación: ajustá tu estrategia de búsqueda hacia roles más cercanos a tu experiencia actual.""",
"""Tu perfil muestra una alineación baja con la oferta laboral. Se detectan diferencias importantes entre los requisitos del puesto y tu experiencia actual. Esto suele ubicar la candidatura fuera de las prioridades iniciales del proceso. Recomendación: reforzá en tu CV aquellas competencias que sí estén vinculadas a tus objetivos profesionales.""",
"""El análisis refleja que tu perfil comparte pocos puntos en común con el puesto. Esto indica que la búsqueda apunta a un perfil con otra especialización o trayectoria. Recomendación: enfocá tus postulaciones en posiciones donde tus habilidades tengan mayor protagonismo.""",
"""La compatibilidad entre tu CV y la oferta es baja. Se identifican brechas relevantes en habilidades, experiencia o enfoque profesional. Este escenario suele reducir las probabilidades de avanzar en esta vacante específica. Recomendación: evaluá si querés reorientar tu perfil hacia este tipo de roles o buscar opciones más alineadas.""",
"""Tu candidatura presenta una coincidencia limitada con los requisitos del puesto. Las competencias principales del rol no aparecen reflejadas con suficiente claridad en tu perfil actual. Recomendación: destacá mejor tus fortalezas o buscá oportunidades que valoren más tu perfil.""",
"""El análisis indica un encaje reducido entre tu perfil y la oferta. Esto no implica que tu CV sea débil, sino que el puesto apunta a un conjunto de habilidades diferente. Recomendación: priorizá búsquedas donde tu experiencia sea más relevante o desarrollá las competencias necesarias si te interesa este tipo de rol.""",
"""Tu perfil muestra una correspondencia baja con los requisitos del puesto. La empresa parece buscar un perfil con conocimientos o experiencia distintos a los detectados en tu CV. Recomendación: revisá si este tipo de roles se ajusta realmente a tus objetivos profesionales antes de postularte.""",
"""El match detectado es bajo. Existen pocas coincidencias entre tu perfil y lo solicitado por la oferta, lo que suele impactar en la visibilidad del CV dentro del proceso. Recomendación: fortalecé tu perfil en las áreas que te interesan o ajustá tu búsqueda hacia roles más compatibles.""",
"""El nivel de coincidencia con la oferta resulta limitado. Esto suele indicar que la empresa está buscando un perfil con otra orientación técnica o profesional. Recomendación: concentrá tus postulaciones en posiciones donde tus habilidades actuales tengan mayor peso.""",
"""El análisis refleja una compatibilidad baja entre tu perfil y el puesto. La mayoría de los requisitos principales no aparecen cubiertos, lo que reduce las probabilidades de avanzar en esta búsqueda puntual. Recomendación: evaluá si querés incorporar nuevas habilidades o redirigir tu estrategia de búsqueda.""",
"""Tu perfil presenta pocas coincidencias con el rol analizado. Esto sugiere que la vacante está orientada a un tipo de perfil distinto al tuyo actualmente. Recomendación: buscá oportunidades donde tu experiencia tenga mayor alineación o trabajá en adquirir las competencias necesarias.""",
"""La coincidencia detectada es baja. Esto no invalida tu perfil profesional, pero sí indica que la oferta apunta a otro tipo de experiencia o conocimientos. Recomendación: optimizá tu CV destacando tus fortalezas y orientá tus postulaciones hacia roles donde tu perfil resulte más competitivo."""
]

#--funciones
def texto_cv(cv):
    text = extract_text(cv)
    return text

def limpia_cv(cv):
    min = cv.lower()
    sin_saltos = min.replace('\n', '')
    texto_string = str(sin_saltos)
    sin_acentos = unidecode(texto_string)
    sin_caracteres_prohibidos = re.sub(r"[^a-zA-ZáéíóúÁÉÍÓÚñÑ0-9\s\+\#\.\-/]", "", sin_acentos)
    stopwords = [
    "el","la","los","las","un","una","unos","unas",
    "de","del","al","a","en","con","por","para","sin","sobre",
    "entre","hacia","desde","hasta","durante","mediante",
    "y","e","o","u","ni","pero","aunque","sino",
    "que","quien","quienes","cual","cuales","cuyo","cuyos",
    "donde","cuando","como",
    "este","esta","estos","estas","ese","esa","esos","esas",
    "aquel","aquella","aquellos","aquellas",
    "es","son","ser","estar","esta","estan","fue","fueron",
    "ha","han","haber","hay",
    "se","su","sus","lo","le","les","ya","mas","menos",
    "muy","todo","toda","todos","todas",
    "etc","otros","otras","otra","cada"
]
    lista_final = sin_caracteres_prohibidos.split()
    lista_final_filtrada_sw = [i for i in lista_final if i not in stopwords]
    lista_final_filtrada_sw_sd = list(dict.fromkeys(lista_final_filtrada_sw))
    return lista_final_filtrada_sw_sd

def conteo_skills(oferta):
    conteo = 0
    skills_identificadas = [i for i in oferta if i in skills]
    skills_identificadas_sd = list(dict.fromkeys(skills_identificadas))
    for p in oferta:
        if p in skills:
            conteo += 1
    return skills_identificadas_sd

def ident_seniority(cv):
    seniority_identificado = [i for i in cv if i in seniority]
    cantidad_seniority = len(seniority_identificado)
    return seniority_identificado

def detectar_experiencia(texto):
    texto = unidecode(texto.lower())
    patron = r"\+?\d+\s*(ano|anos|year|years)"
    return re.search(patron, texto) is not None

def ident_educacion(cv):
    educacion_identificado = [i for i in cv if i in educacion]
    cantidad_educacion = len(educacion)
    return educacion_identificado

def ident_idioma(cv):
    idioma_identificado = [i for i in cv if i in idiomas]
    cantidad_idioma = len(idioma_identificado)
    return idioma_identificado

def ident_softk(cv):
    sk_identificado = [i for i in cv if i in soft_skills]
    cantidad_educacion = len(sk_identificado)
    return sk_identificado

def balanceo_pesos(categorias_existentes):
    falsas = [k for k, v in categorias_existentes.items() if not v]
    if falsas:
        positivas = [k for k, v in categorias_existentes.items() if v]
        suma_pesos_falsos = sum(pesos_todas_categorias[k] for k in falsas)
        suma_pesos_positivos = sum(pesos_todas_categorias[k] for k in positivas)
        if suma_pesos_positivos > 0:
            balanceo_1 = 100 / suma_pesos_positivos 
            pesos_balanceados =  {
                k: round(pesos_todas_categorias[k] * balanceo_1, 2)
                for k in positivas 
                }
            return pesos_balanceados
        else:
            return "0 coincidencias"
    else:
        return pesos_todas_categorias

def matcheo(oferta,cv):
    resultado_final = {}
    for clave in oferta:
        if clave not in cv:
            continue
        if not isinstance (oferta[clave], list) or not isinstance (cv[clave], list):
            continue
        matcheos = set(oferta[clave]) & set(cv[clave])
        resultado_final[clave] ={
            "coincidencias": list(matcheos),
            "cantidad": len(matcheos),
            "total_oferta": len(oferta[clave])
        }
    return resultado_final

def calculo_match(resultado_final, balanceo):
    resultados_por_categoria = {}
    for categoria, detalle in resultado_final.items():
        if detalle["cantidad"] > 0 and detalle ["total_oferta"] >0:
            calculo = detalle["cantidad"] / detalle["total_oferta"]
            peso = balanceo.get(categoria,0)
            valor_ponderado = calculo * peso
            resultados_por_categoria[categoria] = valor_ponderado
    if not resultados_por_categoria:
        return {}
    return resultados_por_categoria

def score_final (resultados_por_categoria):
    if not resultados_por_categoria:
        return (
            "El análisis no encontró coincidencias relevantes entre tu CV "
            "y la oferta laboral evaluada.\n\n"
            "Esto indica que el perfil requerido apunta a un conjunto de "
            "habilidades, experiencia o seniority diferente al reflejado "
            "en tu CV actual.\n\n"
            "Recomendación: buscá ofertas más alineadas a tu perfil o "
            "ajustá tu CV destacando habilidades clave relacionadas con el rol."
        )    
    score = round(sum(resultados_por_categoria.values()))
    if score >= 80:
        texto = random.choice(textos_ideal)
    elif score >= 60:
        texto = random.choice(textos_muy_bueno)
    elif score >= 40:
        texto = random.choice(textos_parcial)
    else:
        texto = random.choice(textos_bajo)

    return f"Score de Matcheo: {score} \n\n Análisis:\n\n{texto}"

