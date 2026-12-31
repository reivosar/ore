class CreateTodos < ActiveRecord::Migration[7.2]
  def change
    create_table :todos do |t|
      t.string :text, null: false
      t.boolean :done, null: false, default: false

      t.timestamps
    end
  end
end
