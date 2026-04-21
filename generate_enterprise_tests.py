import os

base_dir = r"e:\compiler_project\test_cases"
os.makedirs(base_dir, exist_ok=True)

def generate_file_1():
    # Django models
    content = "from django.db import models\nimport uuid\nfrom datetime import datetime\n\n"
    # Generate 50 realistic models
    model_names = [f"EnterpriseEntity{i}" for i in range(1, 60)]
    for name in model_names:
        content += f"""class {name}(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    reference_code = models.CharField(max_length=100, unique=True)
    metadata = models.JSONField(default=dict, blank=True)
    status = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{name}-{{self.reference_code}}"
        
    def archive(self):
        self.is_active = False
        self.save()
        
"""
    content += """
class AdvancedAnalyticsDashboard(models.Model):
    dashboard_name = models.CharField(max_length=255)
    owner_id = models.IntegerField()
    # ERROR: Using keyword 'class' as a variable
    class = models.CharField(max_length=50, default="Standard")
    
    def render(self):
        pass
"""
    with open(os.path.join(base_dir, "test_1_invisible_character.py"), "w") as f:
        f.write(content)

def generate_file_2():
    # C Matrix Math Library
    content = "#include <stdio.h>\n#include <stdlib.h>\n#include <math.h>\n\n"
    
    for i in range(1, 60):
        content += f"""
// High performance matrix operation block {i}
void process_tensor_block_{i}(float* input, float* output, int size) {{
    for(int i=0; i<size; i++) {{
        output[i] = (input[i] * 3.14159f) / (float)(i + 1);
        if (output[i] > 100.0f) {{
            output[i] = 100.0f;
        }} else if (output[i] < -100.0f) {{
            output[i] = -100.0f;
        }}
    }}
}}

typedef struct {{
    float data[1024];
    int dimensions[3];
    int is_normalized;
}} Tensor{i};

void init_tensor_{i}(Tensor{i}* t) {{
    t->dimensions[0] = 10;
    t->dimensions[1] = 10;
    t->dimensions[2] = 10;
    t->is_normalized = 0;
}}
"""
    content += """
// Critical Initialization Routine
int initialize_core_subsystem() {
    printf("Starting subsystem initialization\\n");
    // ERROR: Out of bounds array initialization
    int configuration_flags[3] = {1, 2, 3, 4, 5};
    printf("Flag 0 is %d\\n", configuration_flags[0]);
    return 0;
}

int main() {
    initialize_core_subsystem();
    return 0;
}
"""
    with open(os.path.join(base_dir, "test_2_out_of_bounds.c"), "w") as f:
        f.write(content)

def generate_file_3():
    # FastAPI Backend
    content = "from fastapi import FastAPI, HTTPException, Depends\nfrom typing import List, Optional\nimport time\n\napp = FastAPI(title='Enterprise Core API')\n\n"
    content += "global_request_counter = 0\n\n"
    
    for i in range(1, 60):
        content += f"""
@app.get('/api/v1/resource_{i}')
async def get_resource_{i}(limit: int = 10, offset: int = 0):
    \"\"\"Fetches resource {i} with pagination.\"\"\"
    start_time = time.time()
    results = [{{'id': j, 'name': f'Item {{j}}'}} for j in range(offset, offset + limit)]
    process_time = time.time() - start_time
    return {{'data': results, 'meta': {{'process_time_ms': process_time * 1000}}}}

@app.post('/api/v1/resource_{i}')
async def create_resource_{i}(payload: dict):
    if not payload:
        raise HTTPException(status_code=400, detail='Empty payload')
    return {{'status': 'created', 'resource_id': {i} * 1000}}
"""
    content += """
@app.get('/api/v1/health/metrics')
async def get_metrics():
    # ERROR: Modifying global without 'global' keyword
    global_request_counter += 1
    return {"status": "healthy", "requests_served": global_request_counter}
"""
    with open(os.path.join(base_dir, "test_3_python_scope.py"), "w") as f:
        f.write(content)

def generate_file_4():
    # C Network Protocol Parser
    content = "#include <stdio.h>\n#include <stdint.h>\n#include <stdlib.h>\n#include <string.h>\n\n"
    
    for i in range(1, 50):
        content += f"""
// Protocol packet handler {i}
typedef struct {{
    uint32_t header_magic;
    uint16_t version;
    uint16_t flags;
    uint32_t payload_length;
    uint8_t checksum[16];
}} PacketHeaderV{i};

int validate_packet_v{i}(PacketHeaderV{i}* header) {{
    if (header->header_magic != 0xDEADBEEF) return -1;
    if (header->version != {i}) return -2;
    int sum = 0;
    for(int j=0; j<16; j++) sum += header->checksum[j];
    if (sum == 0) return -3;
    return 0;
}}

void process_payload_v{i}(uint8_t* data, uint32_t length) {{
    for(uint32_t i=0; i<length; i++) {{
        data[i] ^= 0xAA; // Simple decryption
    }}
}}
"""
    content += """
void handle_critical_connection() {
    int active_connections = 10;
    int *conn_ptr = &active_connections;
    
    printf("Managing connection pool...\\n");
    
    // ERROR: Missing pointer dereference assignment
    conn_ptr = 20; // Should be *conn_ptr = 20;
    
    printf("Active connections updated to %d\\n", active_connections);
}

int main() {
    handle_critical_connection();
    return 0;
}
"""
    with open(os.path.join(base_dir, "test_4_pointer_deref.c"), "w") as f:
        f.write(content)

def generate_file_5():
    # Machine Learning Pipeline (math.py shadow test)
    shadow_dir = os.path.join(base_dir, "shadow_test")
    os.makedirs(shadow_dir, exist_ok=True)
    
    content = "import pandas as pd\nimport numpy as np\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import train_test_split\nimport logging\n\n"
    content += "logging.basicConfig(level=logging.INFO)\nlogger = logging.getLogger(__name__)\n\n"
    
    for i in range(1, 40):
        content += f"""
class FeatureTransformerV{i}:
    def __init__(self, col_name):
        self.col_name = col_name
        self.mean_val = 0.0
        
    def fit(self, df):
        if self.col_name in df.columns:
            self.mean_val = df[self.col_name].mean()
            logger.info(f'Fitted transformer {i} on {{self.col_name}} with mean {{self.mean_val}}')
            
    def transform(self, df):
        df_out = df.copy()
        if self.col_name in df_out.columns:
            df_out[self.col_name] = df_out[self.col_name].fillna(self.mean_val)
            df_out[f'{{self.col_name}}_scaled'] = (df_out[self.col_name] - self.mean_val) / (df_out[self.col_name].std() + 1e-9)
        return df_out
"""
    content += """
def calculate_advanced_metrics(y_true, y_pred):
    # ERROR: Circular import / module shadowing
    import math
    mse = np.mean((y_true - y_pred)**2)
    rmse = math.sqrt(mse)
    return rmse

if __name__ == "__main__":
    print("Running enterprise ML pipeline...")
    # Simulate execution
    calc = calculate_advanced_metrics(np.array([1,2,3]), np.array([1,2,2.5]))
    print(f"RMSE: {calc}")
"""
    with open(os.path.join(shadow_dir, "math.py"), "w") as f:
        f.write(content)

def generate_file_6():
    # Large Embedded C
    content = "#include <stdio.h>\n#include <stdint.h>\n#include <stdbool.h>\n#include <string.h>\n\n"
    
    for i in range(1, 60):
        content += f"""
// Hardware peripheral definition block {i}
#define PERIPHERAL_{i}_BASE_ADDR (0x40000000 + ({i} * 0x1000))

typedef struct {{
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
    volatile uint32_t INTERRUPT_FLAG;
}} Peripheral{i}_TypeDef;

#define PERIPHERAL_{i} ((Peripheral{i}_TypeDef*) PERIPHERAL_{i}_BASE_ADDR)

void peripheral_{i}_init(uint32_t baud_rate) {{
    PERIPHERAL_{i}->CONTROL_REG &= ~0x01; // Disable
    PERIPHERAL_{i}->DATA_REG = baud_rate;
    PERIPHERAL_{i}->INTERRUPT_MASK = 0xFFFFFFFF; // Mask all
    PERIPHERAL_{i}->CONTROL_REG |= 0x01; // Enable
}}

bool peripheral_{i}_ready() {{
    return (PERIPHERAL_{i}->STATUS_REG & 0x02) != 0;
}}
"""
    content += """
struct NetworkConfig {
    int id;
    char hostname[50];
    uint32_t ip_address;
};

void setup_network_interface() {
    struct NetworkConfig conf;
    conf.id = 1;
    conf.ip_address = 0xC0A80101; // 192.168.1.1
    
    // ERROR ON LINE ~680: Trying to assign a string with '=' instead of strcpy
    conf.hostname = "enterprise-router-01"; 
    
    printf("Configured %d\\n", conf.id);
}

int main() {
    setup_network_interface();
    return 0;
}
"""
    with open(os.path.join(base_dir, "test_6_large_c_file.c"), "w") as f:
        f.write(content)

def generate_file_7():
    # Large Payment Processor Py
    content = "import logging\nimport uuid\nimport time\nimport hashlib\nfrom datetime import datetime, timedelta\n\n"
    content += "logger = logging.getLogger('EnterprisePaymentGateway')\n\n"
    
    for i in range(1, 50):
        content += f"""
class TransactionValidatorV{i}:
    \"\"\"Complex validation rules for transaction type {i}.\"\"\"
    def __init__(self, strict_mode=True):
        self.strict_mode = strict_mode
        self.rule_id = f'RULE_V{i}_{{uuid.uuid4().hex[:8]}}'
        
    def validate(self, payload: dict) -> bool:
        logger.debug(f'Validating payload against {{self.rule_id}}')
        if 'amount' not in payload:
            return False
        if payload['amount'] < 0:
            logger.warning('Negative amount detected.')
            return False
        if self.strict_mode and 'currency' not in payload:
            return False
        
        # Simulate complex cryptographic check
        hash_val = hashlib.sha256(str(payload).encode()).hexdigest()
        if hash_val.startswith('000'):
            return False
            
        time.sleep(0.001) # Simulate network call
        return True

class PaymentGatewayAdapter{i}:
    def __init__(self, endpoint: str):
        self.endpoint = endpoint
        self.timeout = 30.0
        
    def execute_call(self, data):
        return {{"status": "success", "ref": f"EXT_{i}_{{int(time.time())}}"}}
"""
    content += """
class EnterprisePaymentProcessor:
    def __init__(self):
        self.status = "active"
        self.balance = 1000000.00
        self.currency = "USD"
        self.processor_id = str(uuid.uuid4())

    def process_refund(self, amount: float, reason: str):
        logger.info(f"Processing refund of {amount} for reason: {reason}")
        if self.status == "active":
            if amount <= 0:
                raise ValueError("Refund amount must be positive")
                
            # ERROR ON LINE ~850: Typo in the class attribute name
            self.balnce = self.balnce - amount
            
            logger.info(f"Refund successful. New balance: {self.balance}")
            return True
        logger.error("Processor is inactive.")
        return False

if __name__ == "__main__":
    processor = EnterprisePaymentProcessor()
    processor.process_refund(500.0, "Customer dissatisfied")
"""
    with open(os.path.join(base_dir, "test_7_large_py_file.py"), "w") as f:
        f.write(content)

generate_file_1()
generate_file_2()
generate_file_3()
generate_file_4()
generate_file_5()
generate_file_6()
generate_file_7()
print("Enterprise test files generated successfully.")
