`default_nettype none

module tt_um_dingzhenjiucaihua_mem
    input  wire [7:0] ui_in,    // 8位专用输入引脚
    output wire [7:0] uo_out,   // 8位专用输出引脚
    input  wire [7:0] uio_in,   // 双向引脚（输入）
    output wire [7:0] uio_out,  // 双向引脚（输出）
    output wire [7:0] uio_oe,   // 双向引脚方向控制
    input  wire       ena,      // 芯片总使能信号
    input  wire       clk,      // 系统主时钟
    input  wire       rst_n     // 低电平有效复位
);

    // 1. 定义芯片外部引脚与内部存储单元的物理连线
    wire we      = ui_in[0];    // 0号输入脚作为“写使能 (WE)”
    wire data_in = ui_in[1];    // 1号输入脚作为“写入数据 (Data In)”
    reg  mem_bit;               // 内部 1-bit 物理存储触发器

    // 2. 核心 1-bit 存储单元逻辑（与你在本地仿真的完全一致）
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            mem_bit <= 1'b0;        // 复位清零
        end else if (ena && we) begin
            mem_bit <= data_in;     // 写使能有效时锁存数据
        end
    end

    // 3. 把存储结果输出到芯片引脚，未使用的引脚规范接 0
    assign uo_out  = {7'b0000000, mem_bit}; // 存储的值从 0号输出脚读出
    assign uio_out = 8'b00000000;
    assign uio_oe  = 8'b00000000;

    // 防止未使用的输入引脚在流片综合时产生警告
    wire _unused = &{ui_in[7:2], uio_in, 1'b0};

endmodule
