import os

workspace_dir = r"c:\Users\admin\Desktop\SRM\SRM"
dashboard_path = os.path.join(workspace_dir, "admin-dashboard.html")

with open(dashboard_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

top_html = "".join(lines[:208])
bottom_html = "".join(lines[375:])

files_to_generate = {
    "admin-roles.html": """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Role & Permission Management</h1>
                        <a href="#" class="btn btn-sm text-white px-3" style="background-color: var(--admin-gold);">+ Create Role</a>
                    </div>
                    <div class="admin-card mb-4 overflow-hidden">
                        <div class="card-header-premium">
                            <h6 class="m-0">Active Roles</h6>
                        </div>
                        <div class="table-responsive">
                            <table class="table table-custom table-hover m-0">
                                <thead>
                                    <tr>
                                        <th>Role Name</th>
                                        <th>Users Assigned</th>
                                        <th class="text-center">View</th>
                                        <th class="text-center">Edit</th>
                                        <th class="text-center">Delete</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="fw-bold">Super Admin</td>
                                        <td>1</td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox" checked disabled></div></td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox" checked disabled></div></td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox" checked disabled></div></td>
                                        <td><button class="btn btn-sm btn-light border" disabled><i class="fas fa-lock"></i></button></td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">Teacher</td>
                                        <td>140</td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox" checked></div></td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox"></div></td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox"></div></td>
                                        <td><button class="btn btn-sm btn-light border"><i class="fas fa-edit text-primary"></i></button></td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">Accountant</td>
                                        <td>5</td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox" checked></div></td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox" checked></div></td>
                                        <td class="text-center"><div class="form-check form-switch d-flex justify-content-center"><input class="form-check-input" type="checkbox"></div></td>
                                        <td><button class="btn btn-sm btn-light border"><i class="fas fa-edit text-primary"></i></button></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
""",
    "admin-attendance.html": """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Advanced Attendance Module</h1>
                        <div>
                            <button class="btn btn-sm btn-light border me-2">Daily</button>
                            <button class="btn btn-sm text-white px-3" style="background-color: var(--admin-gold);">Monthly</button>
                        </div>
                    </div>
                    <div class="admin-card mb-4 p-4">
                        <div class="d-flex justify-content-between align-items-center mb-4">
                            <h5 class="fw-bold m-0" style="color: var(--admin-dark);">April 2026</h5>
                            <div>
                                <span class="badge badge-status status-present text-white me-2"><span class="status-dot status-present border border-white me-1"></span> Present</span>
                                <span class="badge badge-status status-absent text-white me-2"><span class="status-dot status-absent border border-white me-1"></span> Absent</span>
                                <span class="badge badge-status status-leave text-white"><span class="status-dot status-leave border border-white me-1"></span> Leave</span>
                            </div>
                        </div>
                        <div class="attendance-grid">
                            <div class="attendance-day text-muted small border-0">Sun</div>
                            <div class="attendance-day text-muted small border-0">Mon</div>
                            <div class="attendance-day text-muted small border-0">Tue</div>
                            <div class="attendance-day text-muted small border-0">Wed</div>
                            <div class="attendance-day text-muted small border-0">Thu</div>
                            <div class="attendance-day text-muted small border-0">Fri</div>
                            <div class="attendance-day text-muted small border-0">Sat</div>
                            
                            <!-- Mock Days -->
                            <div class="attendance-day opacity-50"><span class="date">29</span></div>
                            <div class="attendance-day opacity-50"><span class="date">30</span></div>
                            <div class="attendance-day opacity-50"><span class="date">31</span></div>
                            <div class="attendance-day"><span class="date">1</span><span class="status-dot status-present"></span></div>
                            <div class="attendance-day"><span class="date">2</span><span class="status-dot status-present"></span></div>
                            <div class="attendance-day"><span class="date">3</span><span class="status-dot status-leave"></span></div>
                            <div class="attendance-day"><span class="date">4</span><span class="status-dot status-present"></span></div>
                            <div class="attendance-day"><span class="date">5</span></div>
                            <div class="attendance-day"><span class="date">6</span><span class="status-dot status-present"></span></div>
                            <div class="attendance-day" style="border-color: var(--admin-gold);"><span class="date">7</span><span class="status-dot status-absent"></span></div>
                            
                            <!-- more blank blocks -->
                            <div class="attendance-day"><span class="date">8</span></div>
                            <div class="attendance-day"><span class="date">9</span></div>
                            <div class="attendance-day"><span class="date">10</span></div>
                            <div class="attendance-day"><span class="date">11</span></div>
                        </div>
                    </div>
""",
    "admin-communication.html": """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Communication Panel</h1>
                        <button class="btn btn-sm text-white px-3" style="background-color: var(--admin-gold);"><i class="fas fa-bullhorn me-1"></i> Broadcast Announcement</button>
                    </div>
                    <div class="row">
                        <div class="col-lg-4">
                            <div class="admin-card mb-4 h-100">
                                <div class="card-header-premium">Directory</div>
                                <div class="list-group list-group-flush border-0">
                                    <a href="#" class="list-group-item list-group-item-action p-3 active border-bottom-0" style="background-color: #f8f9fa; color: var(--admin-dark); font-weight: bold; border-left: 4px solid var(--admin-gold);">All Staff</a>
                                    <a href="#" class="list-group-item list-group-item-action p-3">Class 10 Parents</a>
                                    <a href="#" class="list-group-item list-group-item-action p-3 border-bottom-0">Admin Desk</a>
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-8">
                            <div class="admin-card mb-4">
                                <div class="card-header-premium d-flex justify-content-between align-items-center">
                                    <h6 class="m-0">All Staff Channel</h6>
                                </div>
                                <div class="card-body">
                                    <div class="chat-window mb-3">
                                        <div class="chat-bubble chat-inbound">
                                            <strong>Principal:</strong> Please ensure quarterly reports are submitted by Friday.
                                            <span class="chat-time">10:00 AM</span>
                                        </div>
                                        <div class="chat-bubble chat-outbound">
                                            Noted, sir. The system is generating the reports right now.
                                            <span class="chat-time">10:05 AM</span>
                                        </div>
                                        <div class="chat-bubble chat-inbound">
                                            <strong>Mr. Verma:</strong> Will the server downtime affect the downloads?
                                            <span class="chat-time">10:12 AM</span>
                                        </div>
                                    </div>
                                    <div class="input-group">
                                        <input type="text" class="form-control" placeholder="Type message...">
                                        <button class="btn text-white px-4" style="background-color: var(--admin-gold);" type="button"><i class="fas fa-paper-plane"></i></button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
""",
    "admin-audit.html": """
                    <div class="mb-4">
                        <h1 class="page-title mb-0">Audit Logs</h1>
                        <p class="text-muted">Activity timeline for the entire school system.</p>
                    </div>
                    <div class="admin-card p-4">
                        <div class="timeline">
                            <div class="timeline-item">
                                <div class="timeline-date">Today, 14:30</div>
                                <div class="fw-bold" style="color: var(--admin-dark);">Fee Payment Received</div>
                                <div class="text-muted small">Accountant added payment entry for Rohan Sharma (Class 10).</div>
                            </div>
                            <div class="timeline-item">
                                <div class="timeline-date">Today, 10:15</div>
                                <div class="fw-bold" style="color: var(--admin-dark);">Broadcast Sent</div>
                                <div class="text-muted small">Principal sent 'Quarterly Report' notice to 'All Staff'.</div>
                            </div>
                            <div class="timeline-item">
                                <div class="timeline-date">Yesterday, 16:45</div>
                                <div class="fw-bold" style="color: var(--admin-dark);">Settings Updated</div>
                                <div class="text-muted small">Super Admin modified Session Year configuration.</div>
                            </div>
                            <div class="timeline-item">
                                <div class="timeline-date">06 Apr 2026, 09:00</div>
                                <div class="fw-bold" style="color: var(--admin-dark);">Admission Approved</div>
                                <div class="text-muted small">Kabir Kumar's status changed from 'Pending' to 'Admitted'.</div>
                            </div>
                        </div>
                    </div>
""",
    "admin-transport.html": """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Transport Management</h1>
                        <button class="btn btn-sm text-white px-3" style="background-color: var(--admin-gold);">+ Add Vehicle</button>
                    </div>
                    <div class="row mb-4">
                        <div class="col-md-4">
                            <div class="admin-card border-left-success p-3 h-100">
                                <h6 class="font-weight-bold card-title-small">Active Buses</h6>
                                <h2 class="card-value">12</h2>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <div class="admin-card border-left-warning p-3 h-100">
                                <h6 class="font-weight-bold card-title-small">Routes</h6>
                                <h2 class="card-value">8</h2>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <div class="admin-card border-left-info p-3 h-100">
                                <h6 class="font-weight-bold card-title-small">Students Allocated</h6>
                                <h2 class="card-value">450</h2>
                            </div>
                        </div>
                    </div>
                    <div class="admin-card overflow-hidden">
                        <div class="card-header-premium">Bus Routes Details</div>
                        <div class="table-responsive">
                            <table class="table table-custom table-hover m-0">
                                <thead>
                                    <tr>
                                        <th>Vehicle No</th>
                                        <th>Route Name</th>
                                        <th>Driver details</th>
                                        <th>Assigned Students</th>
                                        <th>Action</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="fw-bold">DL-1P-1234</td>
                                        <td>South Zone - Route A</td>
                                        <td>Ramesh (9876543210)</td>
                                        <td>45 / 50</td>
                                        <td><button class="btn btn-sm btn-light border">Details</button></td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">DL-1P-5678</td>
                                        <td>North Zone - Route B</td>
                                        <td>Suresh (9123456789)</td>
                                        <td>38 / 50</td>
                                        <td><button class="btn btn-sm btn-light border">Details</button></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
""",
    "admin-inventory.html": """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Inventory Management</h1>
                        <button class="btn btn-sm text-white px-3" style="background-color: var(--admin-gold);">+ Add Asset</button>
                    </div>
                    <div class="admin-card overflow-hidden">
                        <div class="card-header-premium">School Assets</div>
                        <div class="table-responsive">
                            <table class="table table-custom table-hover m-0">
                                <thead>
                                    <tr>
                                        <th>Item Name</th>
                                        <th>Category</th>
                                        <th>Quantity</th>
                                        <th>Condition</th>
                                        <th>Status</th>
                                        <th>Action</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="fw-bold">HP Laptops</td>
                                        <td>Electronics</td>
                                        <td>40</td>
                                        <td>Good</td>
                                        <td><span class="badge-status badge-admitted">In Use</span></td>
                                        <td><button class="btn btn-sm btn-light border"><i class="fas fa-edit text-primary"></i></button></td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">Library Desktops</td>
                                        <td>Electronics</td>
                                        <td>15</td>
                                        <td>Needs Repair</td>
                                        <td><span class="badge-status badge-pending">Maintenance</span></td>
                                        <td><button class="btn btn-sm btn-light border"><i class="fas fa-edit text-primary"></i></button></td>
                                    </tr>
                                    <tr>
                                        <td class="fw-bold">Chemistry Lab Kits</td>
                                        <td>Lab Equipment</td>
                                        <td>30</td>
                                        <td>New</td>
                                        <td><span class="badge-status badge-admitted">In Use</span></td>
                                        <td><button class="btn btn-sm btn-light border"><i class="fas fa-edit text-primary"></i></button></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
""",
    "admin-settings.html": """
                    <div class="mb-4">
                        <h1 class="page-title mb-0">Settings Upgrade</h1>
                    </div>
                    <div class="row g-4">
                        <div class="col-lg-6">
                            <div class="admin-card p-4 h-100">
                                <h5 class="fw-bold" style="color: var(--admin-dark);">School Branding</h5>
                                <p class="text-muted small">Update main logos and colors.</p>
                                <div class="mb-3">
                                    <label class="form-label small fw-bold">Primary Logo</label>
                                    <input class="form-control" type="file">
                                </div>
                                <div class="mb-3">
                                    <label class="form-label small fw-bold">School Brand Name</label>
                                    <input class="form-control" type="text" value="SRM Public School">
                                </div>
                                <button class="btn text-white w-100 mt-3" style="background-color: var(--admin-dark);">Save Branding</button>
                            </div>
                        </div>
                        <div class="col-lg-6">
                            <div class="admin-card p-4 h-100">
                                <h5 class="fw-bold" style="color: var(--admin-dark);">Session Configuration</h5>
                                <p class="text-muted small">Manage current academic sessions.</p>
                                <div class="mb-3">
                                    <label class="form-label small fw-bold">Current Academic Year</label>
                                    <select class="form-select">
                                        <option>2025-2026</option>
                                        <option selected>2026-2027</option>
                                        <option>2027-2028</option>
                                    </select>
                                </div>
                                <div class="mb-3">
                                    <label class="form-label small fw-bold">Fee Payment Gateway API Key</label>
                                    <input class="form-control" type="password" value="**************">
                                </div>
                                <button class="btn text-white w-100 mt-3" style="background-color: var(--admin-gold);">Update Configuration</button>
                            </div>
                        </div>
                    </div>
"""
}

for filename, inner_content in files_to_generate.items():
    with open(os.path.join(workspace_dir, filename), "w", encoding="utf-8") as f:
        f.write(top_html + inner_content + bottom_html)

print("Generated 7 files successfully.")
