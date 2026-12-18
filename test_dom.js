const fs = require('fs');
let code = fs.readFileSync('script_new_0.js', 'utf8');

global.window = { scrollTo: () => {} };
global.document = {
  getElementById: (id) => ({
    classList: { add: () => {}, remove: () => {} },
    innerHTML: '',
    textContent: '',
    value: 'CSE',
    style: {}
  }),
  querySelectorAll: (sel) => []
};

const testRunner = code + `
console.log('Staff Portal bytes:', renderStaffPortal().length);
State.role = 'admin';
console.log('Admin Portal bytes:', renderAdminPortal().length);
State.role = 'grid_manager';
console.log('Grid Manager Portal bytes:', renderGridManagerPortal().length);
console.log('E1 View bytes:', renderE1View().length);
console.log('E2 View bytes:', renderE2View().length);
console.log('E3 View bytes:', renderE3View().length);
console.log('E4 View bytes:', renderE4View().length);
console.log('Code Explorer bytes:', renderCodeExplorer().length);
console.log('Tests View bytes:', renderTestsView().length);
console.log('Plan View bytes:', renderPlanView().length);
console.log('ALL 11 RENDER VIEWS EXECUTED WITH ZERO ERRORS!');
`;

eval(testRunner);
